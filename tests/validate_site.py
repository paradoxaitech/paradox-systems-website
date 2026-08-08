#!/usr/bin/env python3
"""Static-site validation checks.

Runs without third-party dependencies so CI needs no install step. Verifies:
  * an index.html entry point exists
  * every HTML file is well-formed (tags balanced, no stray closers)
  * every HTML file declares a doctype, <title>, and viewport meta
  * internal links and asset references point at files that exist
  * no obvious credential patterns are committed

Exit code is non-zero if any check fails.
"""
import os
import re
import sys
from html.parser import HTMLParser

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
        'meta', 'param', 'source', 'track', 'wbr'}
# Tags whose closing tag is optional in the HTML spec; unbalanced is not an error.
OPTIONAL_CLOSE = {'p', 'li', 'dt', 'dd', 'option', 'thead', 'tbody', 'tfoot',
                  'tr', 'td', 'th', 'html', 'head', 'body'}

SECRET_PATTERNS = {
    'AWS access key': r'AKIA[0-9A-Z]{16}',
    'Stripe live key': r'sk_live_[0-9a-zA-Z]{20,}',
    'GitHub token': r'gh[pousr]_[0-9A-Za-z]{30,}',
    'Google API key': r'AIza[0-9A-Za-z_\-]{30,}',
    'Private key block': r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
}


class Validator(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
        self.has_doctype = False
        self.has_title = False
        self.has_viewport = False
        self.refs = []

    def handle_decl(self, decl):
        if decl.lower().startswith('doctype'):
            self.has_doctype = True

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'title':
            self.has_title = True
        if tag == 'meta' and attrs.get('name', '').lower() == 'viewport':
            self.has_viewport = True
        for key in ('href', 'src'):
            value = attrs.get(key)
            if value:
                self.refs.append((value, self.getpos()[0]))
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for unclosed, line in self.stack[i + 1:]:
                    if unclosed not in OPTIONAL_CLOSE:
                        self.errors.append(f'line {line}: <{unclosed}> never closed')
                del self.stack[i:]
                return
        if tag not in OPTIONAL_CLOSE:
            self.errors.append(f'line {self.getpos()[0]}: stray </{tag}> with no opening tag')


def check_file(path, root):
    errors = []
    with open(path, encoding='utf-8', errors='replace') as fh:
        content = fh.read()

    parser = Validator()
    parser.feed(content)
    parser.close()
    errors.extend(parser.errors)
    for tag, line in parser.stack:
        if tag not in OPTIONAL_CLOSE:
            errors.append(f'line {line}: <{tag}> never closed')

    if not parser.has_doctype:
        errors.append('missing <!DOCTYPE html>')
    if not parser.has_title:
        errors.append('missing <title>')
    if not parser.has_viewport:
        errors.append('missing viewport meta tag (mobile rendering)')

    for ref, line in parser.refs:
        if re.match(r'^(https?:|mailto:|tel:|data:|javascript:|#|//)', ref):
            continue
        target = ref.split('#')[0].split('?')[0]
        if not target:
            continue
        base = root if target.startswith('/') else os.path.dirname(path)
        resolved = os.path.normpath(os.path.join(base, target.lstrip('/')))
        if not os.path.exists(resolved):
            # A extensionless path may be served as .html by the host.
            if not os.path.exists(resolved + '.html'):
                errors.append(f'line {line}: broken reference "{ref}"')

    for name, pattern in SECRET_PATTERNS.items():
        if re.search(pattern, content):
            errors.append(f'possible committed credential ({name})')

    return errors


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
    html_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in {'.git', 'node_modules', 'dist', 'build'}]
        html_files.extend(os.path.join(dirpath, f) for f in filenames if f.endswith('.html'))

    if not os.path.exists(os.path.join(root, 'index.html')):
        print('FAIL: no index.html entry point at site root')
        return 1
    if not html_files:
        print('FAIL: no HTML files found')
        return 1

    failed = 0
    for path in sorted(html_files):
        rel = os.path.relpath(path, root)
        errors = check_file(path, root)
        if errors:
            failed += 1
            print(f'FAIL {rel}')
            for err in errors:
                print(f'  - {err}')
        else:
            print(f'ok   {rel}')

    print(f'\n{len(html_files) - failed}/{len(html_files)} files passed')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())

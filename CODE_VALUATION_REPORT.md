# Code Valuation Report — paradox-systems-website

*Methodology: "Standards Evaluators Use to Value Code Projects" (financial, quality/debt,
effort/size, and risk lenses, triangulated per Section 5 of that document). Automated,
repo-only assessment — market- and income-approach inputs (revenue, comparables) are
external data this analysis does not have.*

## Executive summary

| | |
|---|---|
| **Indicated value range (cost approach, net of debt)** | **$37,949 – $70,477** (mid $54,213) |
| Technical Debt Ratio (SQALE) | 0.0% — **Grade A** |
| Source lines of code (code only) | 1,374 |
| COCOMO II effort to recreate | 4.2 person-months |
| Risk flags | no test files detected; no LICENSE file (IP clean-title gap) |

## 1. Size & composition (SLOC counter)

Tracked files: 3 · Code SLOC: **1,374** · All lines incl. docs/config: 1,403
(counted with cloc over git-tracked files; vendored, generated, lockfile, and minified content excluded)

| Language | SLOC |
|---|---|
| HTML | 1,374 |
| YAML | 29 |

## 2. Effort & cost estimation (COCOMO II, SLOC costing)

- **COCOMO II (nominal)**: Effort = 2.94 × EAF × KSLOC^E with EAF = 1.00, E = 1.0997 →
  **4.2 person-months**; nominal schedule ≈ 5.8 months.
- **Replacement cost (cost approach)**: 4.2 PM × ~$13,000/PM loaded → **$54,213**.
- **SLOC-costing sanity check**: 1,374 lines × 0.06 dev-days/line × $600/day = $49,464.

## 3. Quality & technical debt (ISO 25010/5055, SQALE, Maintainability Index)

| Metric | Value |
|---|---|
| Functions analyzed | 0 (in 0 files) |
| Avg cyclomatic complexity | 0 (max 0) |
| Functions CCN 11–15 / >15 | 0 / 0 |
| Functions >100 NLOC | 0 |
| TODO/FIXME/HACK markers | 0 |
| Maintainability Index | not computable (no parseable code files) |

**SQALE technical-debt calculation** (remediation-effort proxies: 0.5d per CCN>15 function,
1h per CCN 11–15 function, 0.25d per >100-line function, 20min per TODO-class marker):

- Remediation effort: **0.0 dev-days** ($0)
- Development cost basis: 1,374 SLOC × 0.06 dev-days/line
- **TDR = 0.0% → Grade A** (A <5%, B 5–10%, C 10–20%, D 20–50%, E >50%)

## 4. Risk (SBOM-lite, licenses, security signals)

- **Direct dependencies**: none detected · Lockfiles: none
- **Repository license**: none (none found)
- **Tests**: 0 test files · **CI**: 1 workflow(s) ·
  Dockerfile: no · SECURITY.md: no
- No `.env`-style files committed.
- No hardcoded-credential patterns matched in tracked files.

*Not covered without external feeds: CVE/CVSS lookup per dependency (run `npm audit` /
`pip-audit` against a live index), full transitive-dependency license classification, and
compliance-certification status (SOC 2 / ISO 27001 / HIPAA / GDPR) — per the standards doc
these act as discounts or deal gates on top of the numbers below.*

## 5. Synthesis — discount stack

| Step | Amount |
|---|---|
| Baseline (cost approach / replacement) | $54,213 |
| − Technical-debt remediation (SQALE) | −$0 |
| = Net indicated value | $54,213 |
| **Presented range (±30%)** | **$37,949 – $70,477** |

Risk items in Section 4 (credentials, license gaps, missing tests/CI) are qualitative
modifiers: in a real transaction they surface as escrow holdbacks, remediation conditions,
or deal gates rather than smooth discounts.

## Assumptions & limitations

- Rates: $600/day blended loaded engineer cost (≈$13,000/person-month); SQALE baseline
  0.06 dev-days per line. All figures scale linearly with these assumptions.
- COCOMO II run at nominal cost drivers (EAF = 1.00) and nominal scale factors — no
  project-specific calibration.
- Remediation effort uses static-analysis proxies, not a SonarQube-class ruleset; treat TDR
  grade as directional.
- Cross-language Maintainability Index uses an approximated Halstead Volume (raw token
  counts, comments included), which biases scores low — compare repos against each other,
  not against the standard 65/85 thresholds. The Python (radon) figure, where present, is exact.
- No market or income approach: requires revenue/ARR and comparable-transaction data.
- Secret-pattern matches are heuristic; confirm each before acting.

*Generated automatically on branch `claude/standards-validation-uecuq6`.*


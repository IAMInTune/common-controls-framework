# Unified control framework case study

Also called a common controls framework.

One set of 102 controls for SOC 2, ISO 27001:2022, GDPR, HIPAA and NIST CSF 2.0, applied to a fictional company. Practice project: the company, findings and dates are all made up.

## The problem

Grovelark Analytics is a 140-person software company that forecasts demand for grocery stores. It has a SOC 2 Type II report and wants ISO 27001 to win larger chains. It also has an Irish office, EU customers and a request for pharmacy forecasting, which would bring in health data.

Running five separate programs would mean collecting much of the same proof again and again. This framework does each control once and uses it everywhere it counts.

## Results on December 28, 2026

74 controls are working, 25 have open work and 3 do not apply.

| Framework | Why it matters here | In scope | In place | Partly | Not yet |
| --- | --- | --- | --- | --- | --- |
| SOC 2 | Current report: Security, Availability, Confidentiality | 38 | 17 | 20 | 1 |
| ISO 27001:2022 | 2027 goal | 118 | 82 | 22 | 14 |
| GDPR | Irish office and EU customers | 33 | 13 | 13 | 7 |
| HIPAA | Getting ready; no health data yet | 60 | 33 | 14 | 13 |
| NIST CSF 2.0 | Guide for the whole program | 106 | 76 | 19 | 11 |

A requirement is in place only when every control mapped to it is working. One gap moves it to Partly. That is stricter than an audit, which can report a problem as an exception.

## What to fix first

| Due | Gap | Fix |
| --- | --- | --- |
| Jan 22 | The AI agent can order stock with no approval | Store approval, daily limits and an off switch |
| Jan 29 | 9 of 140 staff sign in with text-message codes | Passkeys |
| Feb 12 | 14 engineers have standing AWS admin rights | Cut to 3, with short approved access for others |
| Mar 5 | Recovery was last tested 14 months ago | Full test against an 8-hour target |
| Mar 26 | No one watches alerts at night | 24/7 monitoring provider |

If the work due by the end of March is finished and tested, SOC 2, GDPR and NIST CSF have no open gaps left. ISO 27001 still needs its first internal audit, due in April.

## Decisions I made

- **Scope comes first.** Processing Integrity and Privacy are not in the SOC 2 report, so they are not scored.
- **HIPAA is readiness, not compliance.** Grovelark would be a business associate. It needs a health data risk analysis, signed agreements and a monthly access review before launch.
- **Some gaps affect one framework.** A missing GDPR transfer review does not lower the SOC 2 score.
- **Gaps match the risk register.** Dates and owners tie to the [risk assessment case study](https://github.com/IAMInTune/risk-assessment-case-study).

## Files

| File | What it holds |
| --- | --- |
| [common_controls.csv](common_controls.csv) | Every control with its status, finding, plan, owner and framework mappings |
| [scope_notes.csv](scope_notes.csv) | What is out of scope and why, plus extra HIPAA work |
| [readiness.py](readiness.py) | Calculates the results above |

Run `python3 readiness.py` for the summary, or `python3 readiness.py "SOC 2"` to list open requirements. It needs Python 3 and nothing else.

## Limits

- The mappings are my judgment, not an official crosswalk. An auditor should review them.
- A mapping means a control supports a requirement. It does not prove compliance.
- GDPR and HIPAA duties depend on the facts and need legal review.
- Based on the rules in force in December 2026. HIPAA Privacy Rule changes apply from July 19, 2027, and new SOC 2 criteria are in draft.

Product and company names belong to their owners. This project isn't affiliated with or endorsed by them.

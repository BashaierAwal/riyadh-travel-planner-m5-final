
## Current review study

The new OpenAI study uses separate matched cohorts; partial Gemini records remain historical evidence. See the [provider amendment and fixed comparison plan](openai_study/PROTOCOL.md). All **540 revised attempts are complete and replay-verified**. See the [results and evidence](openai_study/PROGRESS.md). Written permission was obtained to redistribute the processed Riyadh Mall dataset with proper attribution. Redistribution permission for the restaurant dataset remains pending.

# Riyadh Travel Planner — M5 Evaluation

The revised M5 report and evaluation instrument are available in this repository. The approved datasets, original twenty cases and sixty V3 baseline records are preserved. Twenty separate hard cases add distance, hotel-cost and competing-interest constraints.

- [Revised M5 report](reports/M5_REPORT.md)
- [Primary V3 results, variation and pass³](reports/BASELINE_V3_RESULTS.md)
- [Original twenty cases and twenty added cases](revision/cases/)
- [Current OpenAI study scope](openai_study/PROTOCOL.md)
- [Current run and completion instructions](openai_study/README.md)
- [Shared checking and repair protocol](openai_study/PROTOCOL.md)
- [Review changes and evidence](revision/STATUS.md)
- [Dataset references and licence checks](revision/DATA_SOURCES.md)

M5 reports the original single-agent baseline and defines the extended evaluation. The matched single-agent versus team comparisons and model/component experiments were completed as part of M6. The revised OpenAI results and saved evidence are documented in [study progress](openai_study/PROGRESS.md) and are separate from the historical M5 findings.

Dataset references and displayed licences have been checked. Written permission was obtained from the Riyadh Mall dataset owner to include the processed dataset in a public GitHub research repository with proper attribution. The restaurant dataset owner was contacted to clarify redistribution permissions, and confirmation remains pending. The original processed CSVs have not been changed.

## Read first

- [Revised M5 report](reports/M5_REPORT.md)
- [Final Baseline V3 primary results](reports/BASELINE_V3_RESULTS.md)
- [Historical V2 results — not the final V3 summary](reports/RESULTS.md)
- [Supplementary judge results and limitations](reports/llm_judge/JUDGE_REPORT.md)
- [Evaluation protocol](docs/EVALUATION_PROTOCOL.md)

V3 contains 60 runs from 20 cases and three requested seeds. Of these, 58 returned readable plans and 49 met the structural rules. Mean scores were APM 93.50%, RBM 96.67%, HBM 96.67%, IFR 81.67% and RTC 100%. All failed runs remain included. A separate judge graded the 58 plans with a mean of 4.522/5; those grades are supplementary.

## Research question and task

M5 builds the measurement instrument for comparing a single generalist Riyadh travel planner with a coordinated multi-agent treatment in M6. This repository reports the single-agent baseline, not a completed baseline-versus-treatment comparison. User inputs are duration, selected interests and a Low/Medium/High budget category. Required output: one hotel for the trip, exactly two activities and two restaurants per requested day, valid dataset IDs and no repeated activities. Restaurants may repeat.

## Golden set and scoring

Twenty fixed cases cover durations 1–5 days, three budget categories and single/mixed interests; requested seeds 11/22/33 yield 60 records. There is no single mandatory reference itinerary: ground truth combines fixed structural rules with eligibility filters over the frozen datasets. [golden_contract.json](reports/golden_contract.json) records acceptance rules and eligible-candidate counts, not all eligible place IDs. G05/G08/G15 retain matching-activity ceilings of 90%, 66.67% and 80%; their difficulty does not justify changing denominators or dropping cases.

| Metric | Operational meaning |
|---|---|
| APM | Unique valid matching activities in required slots / (2 × requested days), as a percentage |
| RBM | Valid budget-matching restaurants in required slots / (2 × requested days), as a percentage |
| HBM | One valid budget-matching hotel: 0 or 100 per itinerary |
| IFR | Structural/dataset validity: 0 or 100 per itinerary; averaged over all runs |
| RTC | Distinct required tool names observed in the final attempt / 3, as a percentage |

Missing outputs remain in the primary denominator. IFR does not certify geography, opening hours, live prices or bookings; RTC does not prove correct arguments, tool execution or final grounding. The report separates variation across runs, case means and three seed means using sample SD (n−1). Structural pass³ is 80% of the original cases. An earlier Gemini revised-policy G01 check returned identical readable plans in two runs with requested seed 11; this does not establish general provider determinism. See [the saved seed-check evidence](revision/reports/PREFLIGHT_v2.md).

## Component and end-to-end checks

Component checks test frozen activity/restaurant/hotel search functions for eligibility, filtering, exclusions, limits and repeatability. End-to-end evaluation checks the saved full itineraries. These are complementary: correct tool calls can still end in malformed JSON or an invalid plan. The supplementary 58-plan model judge is separate from the 60-run primary numerical study, with inconsistent feasibility judgments disclosed.

## Verify offline

Use Python 3.11 or 3.12. Clone or download this repository, then run from its root:

```bash
python -m pip install -r requirements.txt
python scripts/verify_submission.py
```

The helper checks the supplied historical TXT hashes, creates a temporary copy, restores those two historical modules there, then independently audits the saved 60-run cohort. Your current code and original evidence are never overwritten. No Gemini key or live model calls are required.

To run all 53 tests, including mocked SDK integration checks:

```bash
python -m pip install -r requirements-gemini.txt
python scripts/run_checks.py
```

The three original CSVs are in data/. The historical files are in historical/. The unchanged archived cohort remains under evidence/cohorts/ as its original integrity-protected ZIP; verification reads it automatically. All source code is available as ordinary folders, rather than inside an outer project ZIP.

## Important distinctions

- scripts/verify_full_cohort.py checks source fingerprints and therefore must run on matching historical code; the new verify_submission.py handles that isolation automatically.
- python -m m5eval.evaluate is a legacy V2 path requiring the original historical source/ tree. It is not the supported V3 verification command.
- notebooks/M5_Baseline_Verification_Clean.ipynb retains the earlier Colab upload workflow and outputs from an earlier run. The repository-root command above is the simpler complete local route.
- reports/llm_judge/M5_LLM_Judge_Evaluation.ipynb is an archived LIVE judge notebook; do not Run all merely to verify saved scores.
- IFR is structural feasibility, not live travel-time or booking certification. RTC is tool-name coverage, not proof of correct final selection.

Based on the [team M5 project](https://github.com/resanrd0522/riyadh-travel-planner-m5). Model and data provenance remain documented in the reports.

## Evidence, dependencies and safe use

The final revision check on 28 November passed all 53 baseline tests, including the SDK integration checks, using the declared dependencies. All 23 revision tests also passed. [Final verification record](reports/M5_REVISION_VERIFICATION.json).

All saved-evidence inputs required by the supported V3 helper are included. Archived notebooks retain historical execution context; they are not automatically equivalent to the supported root command. A run with 45 passing tests and eight SDK tests skipped is possible without optional dependencies; the recorded 53-pass run used the pinned optional SDK. Original source and supplementary judge outputs are retained without claiming that all archived live-generation workflows can be rerun from this export. Credentials must stay outside the repository.

Dataset inclusion supports verification but does not grant additional redistribution or reuse rights. Source descriptions remain in the report; no independent licence clearance is implied by publication. See [PUBLIC_RELEASE_NOTES.md](PUBLIC_RELEASE_NOTES.md) for the export scope and limitations.

## Dataset sources and licences

Source pages were checked on 27 November 2026. The approved processed CSVs remain unchanged.

| Source | Owner | Licence shown |
|---|---|---|
| [Riyadh Entertainment](https://www.kaggle.com/datasets/meshalalsanari/riyadh-entertainment) | Meshal Alsanari | MIT |
| [Riyadh Mall](https://www.kaggle.com/datasets/meshalalsanari/riyadh-mall) | Meshal Alsanari | MIT metadata; the description also states non-commercial research use. Written permission obtained to include the processed dataset in a public GitHub research repository with proper attribution. |
| [Audiala Places](https://github.com/audiala/open-data) | Audiala | CC BY 4.0; Data by Audiala — [audiala.com](https://audiala.com) |
| [Riyadh Restaurants 20K](https://www.kaggle.com/datasets/fahd09/riyadh-restaurants-20k) | Fahd (fahd09) | Unknown; redistribution permission pending. |
| [Riyadh Hotels](https://www.kaggle.com/datasets/mohammedalsubaie/riyadh-hotels) | Mohammed Alsubaie | Apache 2.0 |

Written permission has been obtained from the Riyadh Mall dataset owner to redistribute the processed dataset in a public GitHub research repository with proper attribution. The permission record is retained by the research team. The restaurant dataset owner was contacted to clarify redistribution permissions, and confirmation remains pending.

See [the full source references and checks](revision/DATA_SOURCES.md). No claim of complete redistribution clearance is made. Public availability does not establish redistribution permission. Data without confirmed redistribution rights should not be publicly shared. Any redistribution remains subject to the applicable source terms and permissions.

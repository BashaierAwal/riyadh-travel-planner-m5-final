# Baseline V3 — final primary M5 results

Experiment baseline-v3-20261107: 20 fixed cases × 3 requested seeds = 60 saved records. There are 58 parsed outputs and 49 structurally valid itineraries. Both failed generations remain in the primary denominator.

| Metric | Mean (%) | Sample SD across 60 runs | Sample SD across 3 seed means |
|---|---:|---:|---:|
| APM | 93.5002 | 19.4404 | 2.8868 |
| RBM | 96.6667 | 18.1020 | 2.8868 |
| HBM | 96.6667 | 18.1020 | 2.8868 |
| IFR | 81.6667 | 39.0205 | 2.8868 |
| RTC | 100.0000 | 0.0000 | 0.0000 |

**Structural pass³: 80% (16 of 20 cases pass on all three runs).** This measures the original structural rules, not the added distance or cost constraints.

These values are copied from the unchanged [v3_summary.json](v3_summary.json). Full methods and limitations: [M5_REPORT.md](M5_REPORT.md). Independent audit: [full_cohort_audit.json](full_cohort_audit.json). [RESULTS.md](RESULTS.md) instead preserves older V2 arithmetic.

Supplementary judge results from 10 November 2026: 58 generated plans judged, two generation failures unjudged, overall mean 4.522/5. These use a different scale and denominator and do not replace the primary metrics. See [JUDGE_REPORT.md](llm_judge/JUDGE_REPORT.md).

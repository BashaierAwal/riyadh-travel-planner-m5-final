# Which results should I read?

## Current V3 experiment

Start with [BASELINE_V3_RESULTS.md](BASELINE_V3_RESULTS.md): the final primary results table, distinct from historical RESULTS.md.

- `M5_REPORT.md`: revised method, primary V3 results, pass³, repeated-seed check, harder cases, cost estimates, failure analysis and limitations.
- `v3_summary.json`: saved V3 statistics at their original precision.
- `full_cohort_audit.json`: verification and separate recalculation of all sixty records.
- `v3_tool_trace_checks.json`: checks of recorded tool results.

## Historical and supplementary checks

- `RESULTS.md` and `evaluation.json`: historical V2 arithmetic and offline component/supplementary checks. They are not the V3 experiment summary. Their statements about no model calls refer to the offline check command.
- `verification.log`: an earlier run of 30 tests. This is an unchanged historical log, not the latest test count.
- `colab_integration_verification.log`: later integration verification; the tests use the pinned SDK with simulated HTTP responses. The documented 49-test result does not mean every environment will run all SDK tests without their optional dependencies.
- `live_pilot_audit.json`: the earlier one-case pilot, separate from the formal sixty runs.

Running the frozen evaluation pipeline can regenerate `RESULTS.md` under its original generic heading. This index remains the guide to its historical scope. Original logs and experiment files are not rewritten to look newer.

## Supplementary judge, 10 November 2026

58 saved V3 plans were judged with overall mean 4.522/5; the two generation failures remain unjudged. See [llm_judge/JUDGE_REPORT.md](llm_judge/JUDGE_REPORT.md). The earlier absence of judge grades describes a prior stage, not the final submission status.

## Review extension

The [revised M5 report](M5_REPORT.md) integrates the changes described in the revision folder. The original sixty V3 runs remain the historical M5 baseline. The twenty added H cases and their feasible examples are evaluation-design evidence, separate from the completed model-performance results.

The revised M6 evaluation is complete, with all 540 OpenAI attempts replay-verified. The [revised M6 results](openai_review/M6_REVISED_RESULTS.md) report the matched architecture comparison, component-removal experiments, model comparisons, failures and resource use.

Written permission was obtained from the Riyadh Mall dataset owner to include the processed dataset in a public GitHub research repository with proper attribution. The Riyadh Restaurants 20K dataset owner was contacted to clarify redistribution permissions, and confirmation remains pending. The current permission status is documented in [source licences](../revision/DATA_SOURCES.md).

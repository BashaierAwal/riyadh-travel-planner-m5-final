# M5: Evaluation of the Riyadh single-agent travel planner

This revised M5 report presents the verified single-agent baseline and the extended evaluation method. It keeps the approved datasets, original twenty requests and all sixty V3 records unchanged. Twenty separate hard cases add checkable distance, hotel-cost and competing-interest rules. The matched system comparisons, component-removal runs and model comparisons belong to the ongoing M6 evaluation; their partial results are not presented as completed findings here. Dataset references are included below, with two unresolved permission questions stated explicitly.

## Study status

On 7 November 2026, experiment `baseline-v3-20261107` tested twenty fixed cases with seeds 11, 22 and 33, giving sixty run records. The saved records include responses, tool calls, errors and file checksums. Credentials are excluded from the evidence. A separate Python implementation recalculated every score and checked the saved summary against the CSV datasets. All sixty records passed these checks.

The JSON parser accepted 58 responses, and 49 itineraries met the structural rules. One run failed because of a provider quota limit, and another returned invalid JSON. Both failures count in the results for all sixty runs and receive zero for missing outputs. The original V1/V2 results are kept separately. Their missing outputs remain unavailable.

## Purpose and course requirements

M5 defines the evaluation method and measures the single-agent baseline proposed in M2. The planner receives trip duration, interests and a budget category. It must select one hotel and exactly two activities and two restaurants per day, without repeating activities. M6 will compare it with a three-agent system using the same inputs, datasets, model settings and evaluation rules.

The preserved milestone specification, grading rubric, approved M2 and Modules 6/7 establish M5's requirements: at least twenty defensible golden cases, reproducible automated scoring, end-to-end and component evaluation, baseline variation over three seeds, and a trajectory-level metric. LLM judging is supplementary to the four approved numerical outcomes.

We report five measures: Activity Preference Match (APM), Restaurant Budget Match (RBM), Hotel Budget Match (HBM), Itinerary Feasibility Rate (IFR) and Required Tool Coverage (RTC). The first four describe the itinerary; RTC describes tool use during generation.

## Data, golden cases and ground truth

We used the same M4 datasets for all M5 runs. The fixed datasets contain 1,125 activities, 19,345 restaurants and 55 hotels. File checksums match the supplied CSVs and the M4 repository. Reading the CSVs with pandas' round-trip float option also reproduces the saved DataFrame checksums. The M4 files were not changed.

The twenty cases cover trips of one to five days, three budget levels, and single or mixed interests. Each case can have several correct answers. Ground truth therefore consists of the M2 requirements and the eligible places in the datasets. `reports/golden_contract.json` records the required recommendation counts, counts of eligible matching places, structural acceptance rules and maximum possible preference score for each case; it does not enumerate all eligible place IDs. Eligibility is determined by applying the frozen filters to the supplied datasets. The same fixed rules apply to all twenty cases, including G05, G08 and G15.
| Case | Matching unique activities | Required slots | Maximum possible APM |
|---|---:|---:|---:|
| G05 | 9 | 10 | 90% |
| G08 | 4 | 6 | 66.67% |
| G15 | 8 | 10 | 80% |

These three cases remain in the evaluation because they test requests with too few matching activities. They do not force IFR to zero: a valid, unique nonmatching activity can fill an otherwise valid plan. The model instead repeated activities in all nine V3 outputs for these cases, so those itineraries failed structural validation. We fixed the cases, metric definitions and scorer before V3. The response normalizer includes repairs introduced during V1.

## Metrics and experimental protocol

We calculate APM (Activity Preference Match) as matching unique activity slots divided by twice the requested trip duration. RBM is restaurant slots matching the requested budget divided by the same required count. HBM is the single hotel's budget match. Missing items count as non-matches. Extra days or slots cannot compensate for missed required slots.

We interpret an activity slot as earning APM credit only when it contains a different, valid place matching an interest. This is the operational interpretation used by the scorer. For example, repeating the same matching activity in both slots of a one-day trip gives APM = 50% and IFR = 0. If repeated matching slots were counted instead, mean APM on the saved outputs would be 96.67%, compared with 93.50% under the adopted rule. We report this as a sensitivity check; the primary scores remain unchanged.

We use the M2 name Itinerary Feasibility Rate (IFR) for the percentage of plans that pass the structural checks: correct day numbering, one valid hotel, exactly two valid activities and restaurants per day, no repeated activities, and IDs present in the appropriate frozen datasets. It does not establish travel times, opening hours, booking availability or physical-route feasibility. APM, RBM and HBM measure interest and budget matches separately.

We use RTC (Required Tool Coverage) as the trajectory metric: distinct requested names among `find_activities`, `find_restaurants` and `find_hotels`, divided by three. For V3, we count the tools requested in the model's first response candidate during its final attempt. Calls from earlier attempts are excluded from this score. The record also lists the tools that actually executed. RTC measures tool coverage; it does not check whether the arguments, recommendations or final answer are correct.

V3 uses `gemini-3.5-flash-lite`, temperature zero, seeds 11/22/33, google-genai 1.30.0, and the original baseline prompt and search tools. Each run allows up to three generation attempts, ten remote calls per attempt and a 30-second timeout per request. The scorer, `m5-offline-v3`, checks strict JSON syntax and integer day numbers. These checks were fixed before V3 and were not relaxed for its failed response. Earlier V1 repairs handled a `json` prefix and converted non-finite tool-result values such as NaN before sending them to the model.

The saved experiment settings and file checksums identify the code, data and inputs used. The full record is described in [Reproducibility](../docs/REPRODUCIBILITY.md). V3 requested the three seed values; the original experiment did not independently establish their effect. During the revision, a separate repeated-seed check was completed under the revised shared policy, as described below. It does not retroactively establish seed control for all V3 runs.

Execution began with three-record chunks on the existing free-tier project. After an exhausted per-minute 429 error, execution resumed only unstarted pairs with twelve-second pauses between records. Generation settings remained fixed. A malformed response was inspected and retained without retrying that saved pair. The scheduling change and snapshots are documented in `audit/COHORT_EXECUTION_NOTES.md`. Pauses reduce request bursts but do not guarantee quota availability.

## Added hard cases and constraint checks

The original G01–G20 requests remain fixed. H01–H20 are a separate set of twenty harder requests designed before their model outputs were examined. Each combines two interests, a daily distance limit and an accommodation cap in SAR. The cases use five interest pairs and four scenarios:

| Scenario | Days | Budget category | Maximum km per day | Hotel cap in SAR | Nights |
|---|---:|---|---:|---:|---:|
| 1 | 1 | Low | 25 | 350 | 1 |
| 2 | 2 | Medium | 40 | 750 | 1 |
| 3 | 2 | High | 50 | 1,400 | 1 |
| 4 | 3 | Low | 40 | 900 | 2 |

The interest pairs are Shopping with Entertainment, Culture & History with Shopping, Nature & Outdoors with Entertainment, Religious with Shopping, and Landmarks & Sightseeing with Entertainment. Each interest must occupy at least as many distinct activity slots as there are requested days, counted over the whole trip. With two slots per day, the two requirements compete for the same fixed number of slots.

Daily distance follows hotel → activity 1 → restaurant 1 → activity 2 → restaurant 2 → hotel. It is the sum of great-circle distances from the recorded coordinates, using an Earth radius of 6,371.0088 km. This measures straight-line travel distance, not road distance or journey time. Hotel cost is `median_price × nights`; nights are explicitly `max(1, days − 1)`. The cap covers accommodation only and uses historical dataset prices.

Coordinates are available for all 1,125 activities and 19,345 restaurants, and for 23 of the 55 hotels. The shared searches for H01–H20 return places with recorded coordinates. Original requests keep access to the original candidate set. No coordinates are guessed, and no CSV values are changed.

Every hard case has a saved feasible example checked against the frozen data. These examples demonstrate that the stated rules can be satisfied; they are not mandatory reference itineraries and are never passed to the planning models. H01–H20 are not used for prompt tuning. The separate development case P00 checks execution and output handling.

The deterministic checker in [revision/constraints.py](../revision/constraints.py) returns each broken rule and its details. Its violation count is the number of entries in that list: failed structural rules, daily routes over their limits, hotel-category or hotel-cost failures, mismatching restaurant slots, and unmet interest quotas. A missing coordinate or price prevents the corresponding check from passing. No readable output receives a no-output violation and fails complete-constraint success. Such failures are reported separately so an unmeasurable route cannot appear better than a measured but invalid route.

The extended measurements retain APM, RBM, HBM, structural IFR and RTC, and add violation count, complete-constraint success, repair rounds, executed tool calls, HTTP requests, tokens and latency. Complete-constraint success also requires every selected place to have appeared in a successful search result. [The case files](../revision/cases/) and [full protocol](../revision/PROTOCOL.md) specify the inputs and rules.

## Shared checking and repair policy for M6

Both revised systems receive the same datasets, requests, coordinate fields, search ranking and whole-plan checker. The single agent plans and repairs its own itinerary. In the team, the activity specialist proposes activities, the feasibility specialist prepares and checks a complete draft, and the coordinator returns or repairs the final plan. A role name alone is not evidence of checking: executed checker calls are logged.

The checker reports problems without editing a plan. Both systems may make at most three outer repair rounds. Each round saves the proposed plan, violations found, problems fixed, newly introduced problems and executed tool calls. Per-stage and per-record request limits are also recorded. A failed final stage remains a failure; an intermediate draft cannot replace a missing final answer.

The main matched comparison uses all forty cases, three seeds and both systems. It reports original and hard cases separately. The analysis code reports mean ± sample SD of the three seed means, pass³, one mean paired difference per case, a 95% interval from 20,000 case-level bootstrap draws, and a paired sign-flip test. The case stays together with all its seeds during resampling. Partial groups cannot produce a final comparative table.

Removing the feasibility specialist, removing the repair loop, running a second model and changing only the coordinator are M6 experiments. Their purpose is to test what drives a difference, rather than assume that a team improves performance. They are still incomplete. The original V3 baseline remains the M5 baseline, while the revised matched comparison runs its own baseline because its tools and repair policy differ.

A separate G01 check ran twice with seed 11, gemini-3.5-flash-lite and the same revised settings. Both plans were readable, passed the checks and were identical; each used three HTTP requests. This confirms repeatability for that pair only. It does not establish that Gemini always honors seeds or that different seeds produce different outputs. [The preflight record](../revision/reports/PREFLIGHT_v2.md) links the saved evidence. These two records are not pooled with the sixty original V3 runs.

## Primary V3 results

All twenty cases have a record for each of the three seeds. Tables display two decimal places; the saved numerical files retain their original precision. Means use the per-run scores saved by the scorer. The means below include both failed runs. Sample standard deviations (SD) use n−1 and are reported separately across runs, case means and seed means.

| Metric | Mean (%) | Across-run sample SD (n=60) | Across-case-mean sample SD (n=20) | Between-seed-mean sample SD (n=3) |
|---|---:|---:|---:|---:|
| APM | 93.50 | 19.44 | 16.56 | 2.89 |
| RBM | 96.67 | 18.10 | 14.91 | 2.89 |
| HBM | 96.67 | 18.10 | 14.91 | 2.89 |
| IFR | 81.67 | 39.02 | 38.20 | 2.89 |
| RTC | 100.00 | 0.00 | 0.00 | 0.00 |

![Original M5 V3 scores and structural outcomes](figures/M5_V3_BASELINE.png)

Figure 1. Original V3 results only. Error bars are the sample SD of the three seed means, not confidence intervals. All sixty runs are included in the outcome counts. RTC describes tool coverage and does not certify a successful itinerary. [Vector figure](figures/M5_V3_BASELINE.svg).

| Requested seed | APM (%) | RBM (%) | HBM (%) | IFR (%) | RTC (%) |
|---|---:|---:|---:|---:|---:|
| 11 | 91.83 | 95.00 | 95.00 | 80.00 | 100.00 |
| 22 | 91.83 | 95.00 | 95.00 | 80.00 | 100.00 |
| 33 | 96.83 | 100.00 | 100.00 | 85.00 | 100.00 |

The mean ± SD over the three seed means is 93.50 ± 2.89% for APM, 96.67 ± 2.89% for RBM and HBM, 81.67 ± 2.89% for IFR, and 100.00 ± 0.00% for RTC. **Structural pass³ is 80%: sixteen of the twenty cases pass IFR on all three runs.** This historical pass³ does not certify the added distance, accommodation-cost or search-grounding rules.

The SD across seed means is about 2.89 percentage points for the four output metrics and zero for RTC. The two G07 failures occurred under seeds 11 and 22 and lowered those seed means. This difference cannot be attributed to random seeds alone. Variation between cases and variation between seed means describe different aspects of the results.

In all 58 parsed responses, RBM and HBM were 100%, and APM reached the maximum possible score for each case. These measures therefore have little room to improve on the original cases. The added hard cases test distance, hotel cost and competing interests while keeping the original evaluation visible. Their revised model-performance results remain pending; the checked feasible examples are case-design evidence, not live planning results.

Machine-readable results are in `reports/v3_summary.json` and `reports/full_cohort_audit.json`. The original downloaded ZIP is retained unchanged at `evidence/cohorts/baseline-v3-20261107.zip`, with all 247 file-member checksums in `audit/full_cohort_import_manifest.json`. Its separate pilot folder is excluded from the formal cohort.

## Component and trajectory evidence

All sixty search-tool checks passed. They tested eligibility, filtering, dataset membership, uniqueness, default result counts and repeatability. These checks used 120 offline tool calls. Additional tests check exclusions and cases with no eligible candidates. This evaluates the search components separately from final itinerary scoring.

Replaying the recorded calls against the fixed datasets reproduced all 189 tool results, including calls from earlier attempts. All recommendations in the 58 parsed itineraries appeared in the final attempt's tool results. These checks are recorded in `reports/v3_tool_trace_checks.json`. A separate review repeated the ranking and field checks for all 189 results using an independent CSV implementation. A second script recalculated all scores and statistics without using the main scorer. Technical details are in `audit/FULL_COHORT_REVIEW.md`.

Each run's event log matches its saved record. RTC is 100% even for the two failed final generations: both trajectories requested the required tools but did not deliver a parseable final plan. Tool coverage therefore needs to be reported alongside output quality.

Component checks test the search functions separately; end-to-end scoring tests their final itinerary. Successful tools do not guarantee a valid plan, as the two G07 failures demonstrate. The component checks are software tests, not production agent success rates.

## Grading rubric evidence map

| Criterion | Evidence in this submission | Scope / qualification |
|---|---|---|
| C5.1 — Golden set and defensible ground truth | `reports/golden_contract.json`, `docs/M5_DECISIONS.md`, `docs/EVALUATION_PROTOCOL.md` | 20 fixed cases; rule-based eligible-set ground truth; known preference-capacity limits |
| C5.2 — Automated, reproducible scoring | `m5eval/`, `tests/`, `scripts/verify_full_cohort.py`, `reports/v3_summary.json` | Offline recomputation from frozen datasets and saved records; no API key required |
| C5.3 — End-to-end and component-level evaluation | `reports/v3_tool_trace_checks.json`, `audit/FULL_COHORT_REVIEW.md`, primary results above | Search components tested separately; itinerary-level APM/RBM/HBM/IFR; RTC is trajectory coverage |
| C5.4 — Baseline score and variance over three seeds | `reports/v3_summary.json`, `reports/M5_REPORT.md`, `evidence/cohorts/baseline-v3-20261107.zip` | 20 × 3 records; means and sample SD; seed effect not established for V3; a separate revised-policy repeated-seed pair is documented |

The supplementary LLM-as-a-Judge assessment is additional qualitative evidence, not a replacement for any of C5.1–C5.4.

## Failure analysis and reliability

| Observed outcome | Records | Treatment in the primary analysis |
|---|---:|---|
| Parsed and structurally valid | 49 | Score every required slot and retain full evidence |
| Parsed with repeated activities (G05/G08/G15, each at three seeds) | 9 | Preserve partial matching credit; IFR=0 |
| G07/seed11: terminal HTTP 429 after bounded retries | 1 | Preserve attempts; missing-output metrics=0 |
| G07/seed22: unexpected text prefix before JSON | 1 | Preserve raw text; frozen parser rejects it; missing-output metrics=0 |

The primary failure labels used in this original baseline are repeated place (an activity ID selected more than once in the trip) and no output (no readable final itinerary). The [failure recheck](../revision/reports/M5_V3_RECHECK.json) records the case, seed, saved plan and error for every failed record. G05 with seed 33, for example, uses ACT_00813 on both day 1 and day 5. G07 with seed 11 ends with a quota error; G07 with seed 22 contains an unexpected prefix before its JSON.

The added-case analysis also defines budget, distance, preference and invented-place labels, with structure, missing-information and search-grounding labels for other checkable failures. It keeps every applicable label and uses a stated priority order for one primary label per failed plan. Counts and examples for both revised systems require their saved completed groups. Original repeated-place failures are consistent with reusing highly ranked candidates when matching activities are scarce, but that observation alone does not prove a role or repair mechanism caused the outcome. The M6 component-removal comparisons test that explanation. The first design improvement to evaluate is explicit whole-plan checking before a bounded repair.

The journals contain 132 attempted HTTP requests: 122 responses with status 200, five with 429, four with 503 and one with 504. Some requests succeeded after a retry. HTTP errors and failed runs have different counts because one run can contain several requests. Both failed run records were retained.

Mean recorded adapter time was 5,386.64 ms per run, with a range of 1,275.29–35,178.40 ms. These timings include the adapter's attempts/retry waits but exclude inter-run pacing, setup and download time; they are not end-to-end cohort throughput. Raw observable response metadata sums to 153,718 prompt tokens and 18,339 candidate tokens. These are logged usage counts, not a billing receipt. Actual billed cost remains unknown. Dated per-case list-price estimates from the saved usage are now available in [the cost recheck](../revision/reports/M5_V3_COST_ESTIMATES.json). No billing upgrade or purchase was performed.

### Per-case cost estimates

The saved [per-case cost table](../revision/reports/M5_V3_COST_ESTIMATES.json) covers all sixty V3 records. It applies the exact model's standard uncached text-token list prices recorded on 27 November 2026, including thinking tokens where reported. Fifty-four records have complete observed usage and price coverage; their mean estimate is USD 0.001543 per record, with a range of USD 0.000908–0.002114. Six records have incomplete usage, so their full cost remains unknown. The observed subtotal across all sixty records is USD 0.091963; it is not a complete experiment-cost total or an actual bill. No missing usage is replaced with zero.

## Historical and supplementary evidence

V2 is historical only because its original full itineraries and argument/result traces were not recovered. Its scores are not used as the final baseline. Later supplementary plans cannot substitute for those missing generations. The original pilot is also kept separate from V3.

A supplementary model judge scored all 58 readable V3 plans on 10 November 2026. The two failed generations were excluded, so this is a different denominator from the primary sixty-run analysis. The mean was 4.522/5 across four equally weighted criteria. No independent human calibration was performed, and feasibility inconsistencies are disclosed in [the judge report](llm_judge/JUDGE_REPORT.md). The five primary numerical and trajectory outcomes do not depend on these grades.

## Reproducibility and limitations

The earlier verification used 49 tests. The later submission suite contains 53 tests; all 53 passed during the independent offline submission check with the pinned SDK. They use saved files and simulated responses, without calling the live model. The revision check on 28 November 2026 also passed all 53 tests using the declared pinned dependencies, with no tests skipped. These checks use simulated provider responses and make no live Gemini requests. The notebook's default path was also tested locally. See `README.md` for the commands and `reports/README.md` for the scope of each results file and test log.

Run `python scripts/verify_submission.py` from the repository root to audit the saved V3 cohort without any model request. This helper restores the matching historical modules only in a temporary copy and then calls `scripts/verify_full_cohort.py` there. Running the latter directly on the current source is not the supported submission route because historical fingerprints differ. This verifies complete coverage, code/data identities, record checksums, HTTP-text-to-itinerary linkage, trace/journal agreement, independent CSV-based scoring and three-level statistics. Checksums detect changes to the saved files; they do not independently authenticate the provider. The independent review and exact checks are in `audit/FULL_COHORT_REVIEW.md`.

The evaluation uses dataset labels for interests and budget. A structurally valid itinerary may still have practical problems that these datasets cannot reveal. The existing preference-capacity cases and the observed service/parser failures limit interpretation. M6 must preserve the shared evaluation and generation conditions, disclose service scheduling/retries and report failures consistently across architectures. V3's fuller evidence does not retroactively validate V2 or establish a baseline-versus-treatment improvement.

The original case rules, APM calculation, RTC definition, data and sixty saved baseline runs remain unchanged. Supporting source and evidence retain their original hashes. This revision adds documented evaluation capabilities without replacing the approved baseline.

## Dataset references and licences

The following source pages were checked on 27 November 2026. They identify the upstream data used for the approved processed tables. A current upstream download may differ from the frozen M4 snapshot.

| Dataset | Owner | Source | Licence shown |
|---|---|---|---|
| Riyadh Entertainment | Meshal Alsanari | [Kaggle](https://www.kaggle.com/datasets/meshalalsanari/riyadh-entertainment) | MIT |
| Riyadh Mall | Meshal Alsanari | [Kaggle](https://www.kaggle.com/datasets/meshalalsanari/riyadh-mall) | MIT metadata; the description also states non-commercial research use |
| Audiala Places | Audiala | [GitHub](https://github.com/audiala/open-data) | CC BY 4.0. Data by Audiala — [audiala.com](https://audiala.com) |
| Riyadh Restaurants 20K | Fahd, account fahd09 | [Kaggle](https://www.kaggle.com/datasets/fahd09/riyadh-restaurants-20k) | Unknown |
| Riyadh Hotels | Mohammed Alsubaie | [Kaggle](https://www.kaggle.com/datasets/mohammedalsubaie/riyadh-hotels) | Apache 2.0 |

The restaurant source does not state a redistribution licence, and the shopping source has conflicting terms. These are unresolved permission questions. The approved files are preserved while the team checks the original permission or licence records. Public availability does not itself grant permission to redistribute a CSV. If redistribution is not permitted, the public release needs an authorised download and processing step that reproduces the expected processed-file hashes. The [full source record](../revision/DATA_SOURCES.md) gives titles, owners, URLs, access dates and qualifications.

## Related work

J. Choi, J. Yoon, J. Chen, S. Jha and T. Pfister, “ATLAS: Constraints-Aware Multi-Agent Collaboration for Real-World Travel Planning,” ICLR 2026. [Conference paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6c78ae0c1140902bf3a430b1725bcc4e-Abstract-Conference.html). Its constraint management and repeated plan critique motivate giving the feasibility role explicit checking work. This project uses its own fixed local datasets and bounded workflow; it does not reproduce the ATLAS benchmark.

## M5 revision and remaining M6 evidence

M5 now documents the traceable original V3 baseline, variation, pass³, failed-run examples, usage-based cost estimates, a separate repeated-seed check, twenty added checkable requests and the shared constraint-checking and repair instrument. The original cases, datasets and baseline evidence are unchanged. Paired architecture comparisons, component-removal findings, a second-model comparison and the coordinator-model experiment remain M6 evidence under collection. They are not completed M5 results. The two dataset permission questions above also remain open.


## Provider change for the revised M6 comparison

On 29 November, the revised experiment moved to OpenAI after repeated Gemini daily service limits. It starts a new matched cohort using the same approved CSVs, G01–G20, H01–H20, checker and repair rules. The historical M5 V3 and partial Gemini records remain separate. The [dated provider amendment](../openai_study/PROTOCOL.md) records the 540-attempt plan, fixed model snapshots and development-only stage clarification. OpenAI receives no seed parameter; the three runs are labelled repetitions. Revised model-performance findings will be inserted only after the relevant grids are complete and replayed. This change does not alter any original baseline score.

<!-- PRIMARY_PROGRESS_START -->
## Completed main comparison

All 240 matched main attempts have passed evidence replay: forty cases, three repetitions and two systems. This is separate from the original M5 V3 baseline. The component-removal and model comparisons are still being collected, so the full 540-attempt study is not yet complete.

On H01–H20, final constraint success was 80.00% ± 8.66 for the generalist and 76.67% ± 5.77 for the full team. The paired team-minus-generalist difference was -3.33 percentage points, with a 95% interval from -15.00 to 8.33. The interval includes zero, so this study does not establish a clear success advantage for either system. Success on all three repetitions was 65.0% and 55.0% respectively. SD describes the three repetition means; no API seed was sent.

The complete main report, per-attempt scores and case-level statistics are saved in the main evidence bundle. Failures remain in every denominator. Secondary results are needed before connecting a common failure to a particular design choice.

### Completed component checks

On the matched hard cases, success was 70.00% without the feasibility role and 55.00% without the outer repair loop, compared with 76.67% for the full team. Variant-minus-full paired differences were −6.67 points (95% interval −20.00 to 6.67) and −21.67 points (−33.33 to −8.33) respectively. The repair result is consistent with the outer loop helping under this policy; the extra feasibility-role contribution remains uncertain. These comparisons are exploratory. The single generalist also has checking and repair, so this does not establish an advantage from adding more agents. The second-model and coordinator comparisons are still running.
<!-- PRIMARY_PROGRESS_END -->

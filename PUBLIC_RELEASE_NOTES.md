
# Final M5 submission: scope and reproducibility

## Included

- Current evaluation/generation modules, tests, verification scripts and documentation.
- Frozen original activity, restaurant and hotel datasets under data/.
- Twenty golden cases and saved acceptance/candidate-count contracts.
- Complete preserved Baseline V3 cohort, pilot evidence and numerical summaries.
- Supplementary judge scores, reasons, summary and archived execution notebook.
- Historical evaluate.txt and experiment.txt plus verify_submission.py for isolated source-fingerprint verification.

## Supported verification

Install requirements.txt, then run python scripts/verify_submission.py from the repository root. The helper verifies historical TXT hashes, creates a temporary copy, restores only the two historical modules there and runs the independent 60-record audit. It makes no new model request and leaves original code/evidence unchanged. Full software tests require optional requirements-gemini.txt; clearly distinguish skipped tests from executed passes.

## Historical material and exclusions

The original course PDFs, historical source/ notebooks and missing V2 full outputs are not supplied. Legacy python -m m5eval.evaluate requires that omitted source/ tree and is not the supported V3 route. Archived notebooks may require historical upload filenames, private source archives or live credentials; their saved outputs are not claims of a fresh execution. The unchanged cohort ZIP is read automatically by the helper; it is an internal integrity-preserved evidence artifact, not an external required attachment.

## Data rights and public visibility

This is a public repository: included datasets and recorded model/tool evidence are visible to everyone. Inclusion in the project export does not establish upstream redistribution rights or grant new rights.

Dataset sources and displayed licences were reviewed on 27 November 2026. Written permission was obtained from the Riyadh Mall dataset owner to include the processed dataset in a public GitHub research repository with proper attribution. The permission record is retained by the research team.

The Riyadh Restaurants 20K source displays an unknown licence. Its owner was contacted to clarify redistribution permissions, and confirmation remains pending.

The original processed datasets and historical experimental records remain unchanged to preserve the integrity and reproducibility of the evaluation. Public availability does not establish redistribution permission. Data and recorded evidence containing material without confirmed redistribution rights should not be publicly shared.

Original sources, licence information and redistribution limitations are documented in [revision/DATA_SOURCES.md](revision/DATA_SOURCES.md) and reports/M5_REPORT.md. Any further redistribution or reuse must comply with the applicable source terms and permissions. No claim of complete redistribution clearance is made, and no blanket open-data or open-source licence is implied.

## Interpretation and provenance

Primary scores, scientific code, original datasets and judge outputs were not changed by submission packaging. Computational audits are automated checks, not independent human annotation or provider attestation. Names and local environment paths were generalized in exported development notes; no human-review claim is substituted. The original review snapshot is preserved outside this export. Actual student contributions must be factual; this repository does not allocate decision-making roles.

IFR is structural feasibility; RTC is narrow tool-name coverage. Supplementary judge scores use 58 plans and do not replace 60-run primary scores. Judge inconsistency, missing timestamp and absent independent human calibration remain disclosed. Do not commit credentials, invent missing measurements or silently replace failed records.

# Contributing to CheetahSense Dataset

Thank you for contributing. This repo only accepts **opt-in** clips where you have consent and rights to share.

## Label rules
- Labels must be one of: `resting`, `hunting`, `distress`.
- `filename` should live in `pending/`.
- `confidence` must be between 0 and 1 (inclusive).
- Keep `notes` concise; no PII.

## Submission flow
1. Use the app and check "contribute" (only low-confidence predictions are pushed).
2. Each contribution appends a row to `labels.csv` and uploads the clip to `pending/`.
3. A validator runs on PRs.

## Corrections and removal
- To correct metadata, open a PR editing `labels.csv`.
- To request removal, open an issue with the filename and reason; we will purge it promptly.

By contributing, you affirm you have rights to share the clip and consent to storage in this private repo.

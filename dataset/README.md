# CheetahSense Dataset

Private dataset repo for pending vocalization clips and metadata.

- Default landing zone: `pending/`
- Metadata appended to `labels.csv`
- Validation runs on PRs via `.github/workflows/dataset-check.yml`

Contributions are opt-in and should only include audio/video you are allowed to share. Pending items may be moved to a curated set after review.

## Structure
- `labels.csv` — filename,label,contributor,notes,confidence,predicted_label,created_utc
- `pending/` — incoming clips (private)
- `validation/validate_labels.py` — lightweight schema checks
- `README_PRIVACY.md` — consent and removal guidance

## Local validation
```bash
python validation/validate_labels.py
```

## Removal / corrections
Open a PR adjusting `labels.csv` and note the reason, or request removal via an issue.

# MMLU-Pro Cleaned

This repository contains a cleaned subset of MMLU-Pro model outputs for item response theory exercises.

## Files

- `mmlu_pro_irt.jsonl`: one JSON object per model-question response.
- `build_mmlu_pro_jsonl.py`: parser used to create the cleaned export from selected MMLU-Pro result archives.
- `selected_models.txt`: models included in the cleaned export.

## JSONL schema

Each line in `mmlu_pro_irt.jsonl` has:

- `answer`: gold answer option.
- `prediction`: model-predicted answer option.
- `correct_label`: `1` if `prediction == answer`, else `0`.
- `category`: MMLU-Pro category.
- `question_id`: MMLU-Pro question identifier.
- `model`: responding model name.

## Coverage

- 9 models
- 12,032 questions per model
- 108,288 rows total

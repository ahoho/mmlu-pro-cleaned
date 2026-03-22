#!/usr/bin/env python3

import argparse
import json
import re
import zipfile
from pathlib import Path


def model_name_from_path(path: Path) -> str:
    name = path.name
    if name.endswith(".zip"):
        name = name[:-4]
    if name.endswith(".json"):
        name = name[:-5]
    if name.startswith("model_outputs_"):
        name = name[len("model_outputs_") :]
    name = re.sub(r"_(?:\d+shots|\d+-shots)$", "", name)
    return name


def load_records(zip_path: Path) -> list[dict]:
    with zipfile.ZipFile(zip_path) as zf:
        json_members = [name for name in zf.namelist() if name.endswith(".json")]
        if not json_members:
            raise ValueError(f"{zip_path} does not contain a JSON member")
        with zf.open(json_members[0]) as fh:
            data = json.load(fh)
    if not isinstance(data, list):
        raise ValueError(f"{zip_path} JSON payload is not a list")
    return data


def normalize_record(record: dict, model: str) -> dict:
    answer = record.get("answer")
    prediction = record.get("pred")
    return {
        "answer": answer,
        "prediction": prediction,
        "correct_label": int(answer == prediction),
        "category": record.get("category"),
        "question_id": record.get("question_id"),
        "model": model,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Combine selected MMLU-Pro model outputs into a single JSONL file."
    )
    parser.add_argument("zip_files", nargs="+", type=Path, help="Input model output zip files.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("MMLU-pro/mmlu_pro_irt.jsonl"),
        help="Output JSONL path.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)

    total = 0
    with args.output.open("w", encoding="utf-8") as out:
        for zip_path in args.zip_files:
            model = model_name_from_path(zip_path)
            for record in load_records(zip_path):
                out.write(json.dumps(normalize_record(record, model), ensure_ascii=True))
                out.write("\n")
                total += 1

    print(f"Wrote {total} rows to {args.output}")


if __name__ == "__main__":
    main()

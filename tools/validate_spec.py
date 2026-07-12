"""Dependency-free structural validation for the specification repository."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    schemas = list((ROOT / "schemas").glob("*.schema.json"))
    assert len(schemas) == 3
    for path in schemas:
        payload = load(path)
        assert payload["$schema"].endswith("2020-12/schema")
        assert payload["type"] == "object"
        Draft202012Validator.check_schema(payload)

    registry = load(ROOT / "diagnostic-codes.json")
    codes = [item["code"] for item in registry["codes"]]
    assert len(codes) == len(set(codes))

    cases = load(ROOT / "conformance" / "expected" / "cases.json")["cases"]
    registered = set(codes)
    for case in cases:
        assert set(case["codes"]) <= registered
        fixture = ROOT / "conformance" / "fixtures" / case["file"]
        assert fixture.exists(), fixture
        assert case["strict_outcome"] in {"accept", "review", "reject"}
        assert case["review_outcome"] in {"accept", "review", "reject"}

    print(f"Validated {len(schemas)} schemas, {len(codes)} codes, and {len(cases)} cases.")


if __name__ == "__main__":
    main()

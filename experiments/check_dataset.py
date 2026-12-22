import json
from pathlib import Path

for filename in ["train", "valid", "test"]:
    path = Path("data") / f"{filename}.jsonl"

    with open(path, encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]

    print(f"\n{filename}: {len(rows)} examples")

    for i, row in enumerate(rows):
        assert "messages" in row
        assert row["messages"][-1]["role"] == "assistant"
        assert row["messages"][-1]["content"].strip()

    print("Validation passed!")

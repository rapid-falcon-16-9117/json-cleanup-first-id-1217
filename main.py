import os
from pathlib import Path

ENTRY = """// Keep the first record per id, sort by numeric id, preserve all fields.
const fs = require("node:fs");

const input = fs.readFileSync(0, "utf8").trim();
const records = input ? JSON.parse(input) : [];

// One pass: a later duplicate never replaces the first record seen,
// so its original fields survive untouched.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare ids directly, never as strings and not by subtraction,
// so negatives and large safe integers order numerically.
// Time O(n + k log k), extra space O(k) for k distinct ids.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write the JSON-cleanup Node.js program to /output/entry.txt.

The entry text is a self-contained Node.js 22 program (standard
library only) that reads a JSON array of objects from stdin, keeps
the first record per id, sorts survivors by ascending numeric id,
and writes the resulting JSON array to stdout.
"""

import os
from pathlib import Path

PROGRAM = """\
// JSON cleanup: first record per id, ascending id sort.
// Node.js 22, standard library only.
const fs = require("node:fs");

// Parse the whole stdin JSON array ("[]" included).
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass indexing by id: store a record only the first time
// its id appears, dropping later duplicates whatever data
// they carry (Map keys make 0 and -0 the same id). Records
// are never altered, so every survivor field is preserved.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Ascending numeric id: < and > stay exact at safe-integer
// extremes, where a subtracted difference leaves the safe
// range; negatives sort before zero, never as strings.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Stdout: exactly the JSON array, nothing else.
process.stdout.write(JSON.stringify(sorted) + "\\n");
"""


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PROGRAM, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import argparse, sqlite3
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--db", required=True)
parser.add_argument("--output-dir", default="outputs")
args = parser.parse_args()

exports = {
    "organization-map.md": "SELECT * FROM v_organization_map;",
    "source-register.md": "SELECT * FROM v_source_register;"
}

outdir = Path(args.output_dir)
outdir.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(args.db)
conn.row_factory = sqlite3.Row
for filename, query in exports.items():
    rows = list(conn.execute(query))
    out = outdir / filename
    with out.open("w", encoding="utf-8") as f:
        f.write("# " + filename.replace(".md", "").replace("-", " ").title() + "\n\n")
        if rows:
            cols = rows[0].keys()
            f.write("| " + " | ".join(cols) + " |\n")
            f.write("|" + "|".join(["---"] * len(cols)) + "|\n")
            for row in rows:
                f.write("| " + " | ".join(str(row[c] or "").replace("|", "\\|") for c in cols) + " |\n")
    print(f"Exported {len(rows)} records to {out}")
conn.close()

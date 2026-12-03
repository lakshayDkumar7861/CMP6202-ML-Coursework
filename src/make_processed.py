"""Create a cleaned, easy-to-open copy of the dataset in data/processed/.

The raw UCI file is kept untouched in data/raw/. It uses semicolons (;) as separators, so Excel shows every
value squashed into column A. This script writes a comma-separated copy with tidy column names, which opens
correctly in Excel. No rows or values are changed.

Run from the project root:   python src/make_processed.py
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.data_prep import PROJECT_ROOT, load_raw  # noqa: E402

OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "students_clean.csv"

df = load_raw()                      # reads the ';' file, strips the hidden tab, fixes 'Nacionality'
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)  # standard comma-separated file

print(f"Saved {OUTPUT_PATH.name}: {df.shape[0]} rows x {df.shape[1]} columns")

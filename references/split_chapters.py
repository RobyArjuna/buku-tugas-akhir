"""
Split tugas_akhir_full.txt into per-chapter .txt files
and print a preview of each chapter's first 400 chars.
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import re

FULL_TXT = "references/tugas_akhir_full.txt"
OUT_DIR  = "references"

with open(FULL_TXT, encoding="utf-8") as f:
    full_text = f.read()

# Split on chapter headings (BAB 1..5)
chapter_pattern = re.compile(
    r"(?m)^[ \t]*(BAB\s+[IVX\d]+)[ \t]*\r?\n",
    re.IGNORECASE
)

# Find all match positions
matches = list(chapter_pattern.finditer(full_text))

# Map roman to arabic for filename
def roman_to_int(s):
    r = {"I":1,"II":2,"III":3,"IV":4,"V":5,"1":1,"2":2,"3":3,"4":4,"5":5}
    return r.get(s.strip().upper(), s.strip())

chapters = {}
for idx, m in enumerate(matches):
    label = re.sub(r"\s+", " ", m.group().strip())          # e.g. "BAB 1"
    num_str = label.split()[-1]                              # "1" or "I"
    num = roman_to_int(num_str)
    start = m.start()
    end = matches[idx+1].start() if idx+1 < len(matches) else len(full_text)
    chapters[num] = (label, full_text[start:end])

# Save each chapter and print preview
for num in sorted(chapters):
    label, content = chapters[num]
    out_path = f"{OUT_DIR}/bab{num}_extracted.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"\n{'='*60}")
    print(f"BAB {num} -> {out_path}  ({len(content):,} chars)")
    print("="*60)
    # Print first 800 chars to see sections
    print(content[:800])
    print("...")

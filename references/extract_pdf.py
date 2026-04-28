"""
Extract text from Tugas_Akhir_Revisi_Roby_Arjuna_FIX2.pdf
and save as full text + per-chapter splits.
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import pdfplumber
import re
import os

PDF_PATH = "references/Tugas_Akhir_Revisi_Roby_Arjuna_FIX2.pdf"
OUT_TXT  = "references/tugas_akhir_full.txt"

# ── 1. Extract all text ──────────────────────────────────────────────────────
print(f"Opening {PDF_PATH} ...")
pages_text = []
with pdfplumber.open(PDF_PATH) as pdf:
    total = len(pdf.pages)
    for i, page in enumerate(pdf.pages, 1):
        t = page.extract_text(x_tolerance=2, y_tolerance=3) or ""
        pages_text.append(t)
        if i % 20 == 0:
            print(f"  page {i}/{total}")

full_text = "\n".join(pages_text)

with open(OUT_TXT, "w", encoding="utf-8") as f:
    f.write(full_text)
print(f"Saved full text -> {OUT_TXT}  ({len(full_text):,} chars)")

# ── 2. Print first 3000 chars so we can see chapter headings ─────────────────
print("\n" + "="*60)
print("PREVIEW (first 3000 chars):")
print("="*60)
print(full_text[:3000])

# ── 3. Try to detect chapter boundaries ─────────────────────────────────────
# Common patterns: "BAB I", "BAB II", "BAB 1", "BAB 2", "CHAPTER 1", etc.
chapter_pattern = re.compile(
    r"(?m)^[ \t]*(BAB\s+[IVX\d]+|CHAPTER\s+[IVX\d]+)[ \t]*\r?\n",
    re.IGNORECASE
)

matches = list(chapter_pattern.finditer(full_text))
print(f"\nFound {len(matches)} chapter headings:")
for m in matches:
    line_no = full_text[:m.start()].count("\n") + 1
    print(f"  Line {line_no:4d}: {m.group().strip()!r}")

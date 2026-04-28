# PA Book — Ralph Loop Plan (Reset)

Created: 2026-04-29
Goal: Konversi ulang seluruh konten PDF Tugas_Akhir_Revisi_Roby_Arjuna_FIX2.pdf
ke dalam file LaTeX per bab, menggunakan tugas_akhir_full.txt sebagai sumber.

Sumber: references/tugas_akhir_full.txt (1762 baris)
Target: chapters/bab1.tex s/d chapters/bab5.tex + references.bib

## Aturan Konversi
- Jangan hardcode nama/NRP — gunakan variabel dari config/variables.tex
- Escape karakter LaTeX: & # % $ ^ _ { } ~ \
- Daftar bernomor → \begin{enumerate}
- Daftar bullet → \begin{itemize}
- Section → \section{} | Subsection → \subsection{}
- Rumus → \begin{equation}
- Tabel → \begin{tblr} (paket tabularray)
- Gambar → \begin{figure}[H] dengan \label dan placeholder % TODO: tambah gambar
- Sitasi [N] → \cite{refN}
- Lewati artefak nomor halaman tunggal (baris seperti "1", "2", dst.)
- Lewati komentar Word (misal "Commented [RA1]: ...")

## Tasks

- [x] BAB 1 — Tulis ulang chapters/bab1.tex dari tugas_akhir_full.txt baris 217-328 — selesai 2026-04-29
- [ ] BAB 2 — Tulis ulang chapters/bab2.tex dari tugas_akhir_full.txt baris 329-685
- [ ] BAB 3 — Tulis ulang chapters/bab3.tex dari tugas_akhir_full.txt baris 686-1060
- [ ] BAB 4 — Tulis ulang chapters/bab4.tex dari tugas_akhir_full.txt baris 1061-1550
- [ ] BAB 5 — Tulis ulang chapters/bab5.tex + update references.bib dari baris 1551-1762

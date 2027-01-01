# Day 9 — Analisis SQL atas lima grup BPO

29 Desember 2026 · [Data bersih](../../03_Data/Clean/README.md) · [Kueri](day9.sql) · [Database SQLite](day9.sqlite)

**TaskUs tumbuh paling cepat, sedangkan Genpact membukukan margin operasi tertinggi pada FY2025.** Pertumbuhan pendapatan dan perubahan pendapatan per pekerja bergerak berbeda pada TaskUs. Pendapatan per pekerja naik 7,15% pada FY2025 dibanding FY2024, tetapi masih 10,80% di bawah FY2020. Jumlah pekerja TaskUs berupa perkiraan. Rasio ini juga dipengaruhi komposisi layanan dan waktu perekrutan.

## Kinerja grup

| Grup | CAGR pendapatan 2020–25 | Pertumbuhan 2025 | Margin operasi 2025 | Perubahan margin 2020–25 (poin persentase) | Perubahan pendapatan per pekerja 2020–25 |
|---|---:|---:|---:|---:|---:|
| TaskUs | 19,88% | 18,95% | 11,88% | +1,35 | −10,80% |
| Concentrix | 15,80% | 2,15% | −9,34% | −15,89 | +23,54% |
| Teleperformance | 12,24% | −0,69% | 10,33% | +0,65 | +40,56% |
| Genpact | 6,49% | 6,56% | 14,77% | +2,94 | Tidak tersedia |
| TTEC Holdings | 1,86% | −3,20% | −5,48% | −15,98 | +31,12% |

[Perbandingan grup](results/company_trends.csv) menggunakan lima interval pertumbuhan majemuk. [Panel tahunan](results/annual_performance.csv) mempertahankan mata uang pelaporan masing-masing grup, EUR untuk Teleperformance dan USD untuk empat grup lainnya. Tahun fiskal Concentrix berakhir November. Seluruh perubahan dihitung dari angka sebelum pembulatan.

- **Profitabilitas.** Concentrix dan TTEC mengalami rugi operasi FY2025 meskipun pendapatan per pekerjanya meningkat sejak FY2020. Margin mencakup penurunan nilai aset masing-masing USD 1.527,726 juta dan USD 207,367 juta. Untuk analisis lanjutan, tandai pula perubahan cakupan grup akibat Webhelp dan Majorel sebagaimana dijelaskan dalam [catatan Day 4](../../02_Secondary_Research/Financial_Data_Day_4.md).
- **Tenaga kerja.** Ada 28 rasio pendapatan per pekerja dan 22 perubahan tahunan yang dapat dihitung. Data Genpact 2025 dan TTEC 2023 hanya memberikan batas bawah jumlah pekerja. Perubahan TTEC 2024 juga kosong karena tidak ada rasio pembanding 2023.
- **Penjualan layanan AI.** Pangsa AI Services dalam pendapatan TaskUs bergerak dari 14,25% pada 2023 ke 13,58% pada 2024 dan 18,10% pada 2025. Catatan AI018 memuat peluncuran layanan konsultasi AI agentik pada 2025. Penjualan layanan dan jumlah kegiatan yang dilaporkan mengukur hal berbeda.

## Uji sensitivitas jumlah karyawan

TaskUs mencatat pertumbuhan pendapatan per karyawan FY2025 sebesar 7,15% dengan jumlah karyawan akhir tahun dan 2,42% dengan estimasi rata-rata awal dan akhir tahun. Selisihnya 4,72 poin persentase berdasarkan angka sebelum pembulatan. Kedua metode belum memperhitungkan waktu perekrutan dan pengunduran diri sepanjang tahun secara penuh.

[Hasil per perusahaan dan tahun](results/headcount_sensitivity.csv) menggunakan jumlah akhir tahun sebelumnya sebagai estimasi awal tahun. Untuk FY2024 dan FY2025, estimasi TaskUs adalah (48.200 + 59.000) / 2 = 53.600 dan (59.000 + 65.500) / 2 = 62.250. Pertumbuhan metode ini memerlukan tiga jumlah akhir tahun berturut-turut. Kolom gap_pp mengurangi pertumbuhan estimasi dari pertumbuhan metode akhir tahun.

## Apa yang dapat dikatakan tentang AI?

[Rekap kegiatan](results/ai_reporting.csv) mencakup 18 kegiatan dalam 17 kelompok tahun, tahap dan status keterkaitan. Sebanyak 13 kegiatan terhubung ke sembilan dari 30 observasi grup–tahun. Tidak satu pun dari 13 kegiatan tersebut memiliki tahun implementasi yang diketahui. Untuk 21 observasi lainnya, cakupan laporan tidak cukup untuk menetapkan apakah AI digunakan. Panel ini belum mendukung estimasi dampak AI terhadap margin atau produktivitas.

[Tiga kegiatan Indonesia](results/indonesia_events.csv) menghasilkan empat baris karena Infomedia melaporkan dua metrik. Klaim kenaikan trafik hingga 30% dengan jumlah pekerja tetap dan peningkatan produktivitas agen hingga 20% mencakup gabungan AI, otomasi dan analitik. TP Indonesia dan Transcosmos Indonesia tercatat pada tahap peluncuran. Panel keuangan grup tidak memisahkan operasi Indonesia.

[Pasangan CSAT](results/csat_comparison.csv) pada pilot AI005 menunjukkan kenaikan dari 72% menjadi 81,8% atau 9,8 poin persentase pada satu klien. [Sembilan kasus](results/case_review.csv) belum mengonfirmasi penggantian vendor secara penuh. [Tujuh indikator ketenagakerjaan](results/staffing_evidence.csv) memisahkan realisasi, rencana dan ekspektasi. W01 mengukur proporsi pimpinan yang melaporkan pengurangan agen, sementara W02 mengukur rata-rata pengurangan di antara organisasi yang melakukannya.

## Menjalankan ulang

Dari akar proyek, jalankan `python 04_Analysis/SQL/run_day9.py` dengan Python 3.10+ dan Node.js 24. [Skrip](run_day9.py) membaca tujuh CSV bersih, mengubah sel kosong menjadi NULL dan menggunakan SQLite bawaan Node.js. Setelah pemeriksaan berhasil, skrip mengganti database dan delapan CSV di folder results. Simpan kueri tambahan di berkas terpisah.

Database memuat tujuh tabel input dan delapan view. Untuk melihat baris FY2025, buka database dan jalankan kueri berikut.

```sql
SELECT company_name, growth_pct, operating_margin_pct, rpe_growth_pct, ai_coverage
FROM annual_performance
WHERE fiscal_year = 2025
ORDER BY operating_margin_pct DESC;
```

Kolom berakhiran `_pct` sudah dalam persen dan `_pp` dalam poin persentase. Pada tabel input, rasio masih dalam pecahan. Gunakan `annual_performance` untuk nilai keuangan karena kegiatan sudah dikelompokkan per grup–tahun. Gunakan `COUNT(DISTINCT event_id)` untuk menghitung kegiatan pada view Indonesia.

# Day 7 — Kualitas dan kesenjangan data

29 Desember 2026 · [Desain riset](../01_Research_Design/Research_Brief.md) · [Matriks bukti](Evidence_Matrix/BPO_Research_Evidence_Matrix.xlsx) · [Skrip audit](../04_Analysis/Python/audit_day7.py)

**Keputusan — lanjutkan pembersihan dan analisis deskriptif.** Lima grup memiliki seri keuangan lengkap selama enam tahun. Namun, tidak satu pun dari 13 catatan AI yang terhubung ke panel memiliki tahun implementasi yang tercatat. Perbandingan kinerja sebelum dan sesudah adopsi AI belum layak dilakukan.

## Hasil rekonsiliasi

| Pemeriksaan | Hasil | Implikasi |
|---|---|---|
| [Input](Raw/company_financial_inputs.csv), [keuangan](Processed/company_financial_performance.csv) dan [panel](Processed/ai_financial_panel.csv) | 30 kunci perusahaan–tahun unik pada masing-masing tabel, FY2020–2025. Input cocok. Margin, pertumbuhan dan pendapatan per pekerja sesuai hitung ulang, termasuk nilai kosong. | Gunakan 30 baris untuk margin, 25 untuk pertumbuhan tahunan dan 28 untuk pendapatan per pekerja. Pertumbuhan FY2020 memerlukan FY2019. |
| Jumlah pekerja | 9 angka tanpa penanda perkiraan, 19 perkiraan, 2 batas bawah. Genpact 2025 >146.500 dan TTEC 2023 >60.000. | Pertahankan penanda perkiraan. Biarkan rasio kosong untuk dua batas bawah. Jangan menyamakan jumlah pekerja grup dengan FTE yang ditagihkan. |
| [Implementasi](Processed/ai_adoption_implementation.csv) dan [hasil AI](Processed/ai_outcomes.csv) | Daftar memuat 18 aktivitas dan 25 metrik. AI018 hanya mencatat peluncuran layanan. Hanya AI017 (Klarna) memiliki tahun implementasi. Ada 9 baris panel dengan catatan dan 21 tanpa catatan. | Empat baris panel memiliki dua catatan. Menggabungkan langsung ke tabel peristiwa akan menggandakan pendapatan beberapa grup. Agregasikan peristiwa dahulu. |
| [Kepuasan](Processed/client_satisfaction.csv) | 15 nilai dari 16 baris. Enam proporsi, tiga skor persen, tiga skor poin, dua CSAT, satu diagnostik. Hanya tiga baris memuat ukuran sampel. | Hindari rata-rata gabungan. R13–R14 dan M008–M009 adalah pasangan CSAT yang sama dari S26. Hitung sekali, perubahan 9,8 poin persentase. |
| [Kasus](Processed/ai_replacement_cases.csv) dan [tenaga kerja](Processed/workforce_outcomes.csv) | Tiga dari sembilan kasus menyebut vendor sebelumnya. Tidak ada penggantian penuh yang terkonfirmasi. Tujuh indikator tenaga kerja berasal dari dua sumber. | Nilai false berarti belum terkonfirmasi. Sampel ini tidak mengukur peluang kehilangan kontrak. Pisahkan rencana perekrutan dari realisasi. |

## Ketergantungan pada sumber

Matriks mencatat 80 indikator berstatus terverifikasi dengan tingkat keyakinan tinggi pada 13 indikator, sedang pada 50 dan rendah pada 17. Kolom sumber merujuk langsung ke 27 dari 52 ID terdaftar. S02 menyumbang 13 indikator, S15 sembilan dan S01 delapan. Ketiganya mencakup 30 dari 80 indikator (37,5%). Saat menilai dukungan untuk suatu hipotesis, kelompokkan klaim berdasarkan studi dan populasi asal.

Audit mencocokkan 40 ID dan URL unik dari [register AI](Raw/ai_source_register.csv) dan [register Day 6](Raw/day6_sources.csv) dengan tautan di workbook. Sebanyak 30 nilai matriks dicocokkan dengan CSV, yaitu E048–E057, E060–E077 dan E079–E080. E058–E059 adalah beban penurunan nilai dan E078 berupa jumlah posisi yang dibahas dalam narasi. Ketiganya berada di luar pemeriksaan angka tersebut.

Audit ini menguji konsistensi berkas lokal. Status verifikasi mengikuti matriks yang sudah ada. Isi publikasi asli dan ketersediaan tautan daring belum diperiksa ulang pada Day 7.

## Bukti yang masih dibutuhkan

Ketujuh hipotesis tetap terbuka. Prioritas tertinggi untuk fokus Indonesia adalah memperoleh data kontrak dan hasil layanan yang dapat dipasangkan. AI014 mencatat penggunaan di klien, sedangkan AI015 dan AI016 mencatat peluncuran. R15 menyebut pengukuran kepuasan Infomedia tanpa nilai. Belum tersedia dasar untuk menghitung tingkat kepuasan nasional atau dampak finansial lokal.

| Hipotesis | Bukti saat ini | Langkah pengujian berikutnya |
|---|---|---|
| H1 — Produktivitas | Waktu penanganan pada kasus tertentu dan rasio keuangan grup berbeda cakupan. | Minta tanggal mulai, volume dan jam kerja untuk proses yang sama sebelum dan sesudah AI. |
| H2 — Kebutuhan tenaga kerja | W01–W05 berasal dari satu survei. C01 memuat keputusan yang dibatalkan. | Bandingkan jam kerja per 1.000 kontak terselesaikan, termasuk pengalihan staf dan perubahan kompleksitas. |
| H3 — Pendapatan FTE | Panel tidak merinci tarif dan FTE tertagih. | Simulasikan tarif × FTE tertagih dengan variasi volume dan minimum kontrak. Tandai asumsi. |
| H4 — Ketergantungan vendor | Belum ada bukti penggantian penuh. Pengurangan sebagian masih mungkin. | Minta perubahan porsi volume alih daya, tanggal efektif dan alasan perubahan dari pembeli. |
| H5 — Layanan hybrid | C05 memiliki CSAT berpasangan tanpa biaya per penyelesaian yang sebanding. | Bandingkan biaya, kontak ulang dan CSAT untuk kanal, periode serta jenis kasus yang setara. |
| H6 — Tarif berbasis hasil | Data kontrak pembanding belum tersedia. | Uji margin FTE dan tarif per penyelesaian pada volume sama, termasuk biaya AI, penalti dan pekerjaan ulang. |
| H7 — Tata kelola | R16 mengukur masalah yang bertahan meski SLA tercapai. | Wawancarai pembeli tentang kasus eskalasi, tanggung jawab kesalahan dan nilai layanan yang bersedia dibayar. |

## Kriteria penerimaan Day 8

1. Pertahankan berkas mentah. Catat alasan nilai kosong untuk tahun dasar, batas bawah, data yang tidak dilaporkan dan peristiwa di luar panel.
2. Jaga satu baris per grup dan tahun. Pisahkan EUR dan USD serta satuan penuh dan juta. Simpan tanggal akhir tahun fiskal. Tandai akuisisi dan penurunan nilai sesuai [catatan keuangan](../02_Secondary_Research/Financial_Data_Day_4.md).
3. Pertahankan 21 baris tanpa catatan AI sebagai status cakupan. Pisahkan pendapatan AI Services TaskUs dari penghematan internal. Simpan tahap implementasi dan tahun laporan secara terpisah.
4. Jalankan kembali `python 04_Analysis/Python/audit_day7.py` dari akar proyek dengan Python 3.10 atau lebih baru. Skrip hanya membaca berkas dan mengembalikan kode keluar 1 bila pemeriksaan gagal. Jika struktur workbook atau cakupan tahun berubah, perbarui pemetaan pemeriksaan.

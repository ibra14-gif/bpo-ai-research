# Keputusan komersial untuk contact center Indonesia

**Rekomendasi.** Uji tarif per kasus pada satu antrean pelacakan pesanan selama 90 hari. Gunakan dua perhitungan untuk kasus yang sama, tetapi tetap tagih dengan kontrak yang berlaku. Tunda perubahan tarif sampai pembeli dan penyedia menyepakati definisi penyelesaian dan menyelesaikan satu siklus rekonsiliasi.

## Dasar keuangan

[Hasil SQL](SQL/results/company_trends.csv) menunjukkan TaskUs tumbuh 19,88% per tahun secara majemuk selama FY2020–25, sementara pendapatan per pekerja turun 10,80% sepanjang periode. Genpact menghasilkan margin operasi FY2025 tertinggi sebesar 14,77%. Marjin Concentrix dan TTEC sudah mencakup beban penurunan nilai. [Analisis Python](Python/BPO_EDA.ipynb) menunjukkan korelasi pertumbuhan penjualan dengan perubahan margin berubah tanda ketika TaskUs dikeluarkan. Sampel ini tidak mengukur pengaruh AI.

TaskUs mencatat pertumbuhan pendapatan per karyawan FY2025 sebesar 7,15% dengan jumlah karyawan akhir tahun dan 2,42% dengan estimasi rata-rata awal dan akhir tahun. Selisihnya 4,72 poin persentase berdasarkan angka sebelum pembulatan. Kedua metode belum memperhitungkan waktu perekrutan dan pengunduran diri sepanjang tahun secara penuh. Lihat [uji sensitivitas](SQL/results/headcount_sensitivity.csv).

## Pohon masalah

1. Apakah volume berkurang? Pecah perubahan menjadi permintaan pelanggan, pangsa pekerjaan yang dialihdayakan dan jumlah kontak ulang per masalah.
2. Apakah unit tagihan berkurang? Cocokkan jam kerja, kapasitas yang dipesan, tarif, batas minimum dan kasus yang diterima.
3. Apakah biaya benar-benar turun? Telusuri jam yang bisa dilepas, waktu transisi, biaya model dan pemeriksaan manusia.
4. Apakah mutu bertahan? Hitung keluhan, pembukaan ulang, kesalahan kritis dan kepuasan menurut jenis kasus.

## Five Forces

Penilaian berikut merupakan hipotesis strategi. Belum ada data pangsa atau wawancara untuk memberi skor industri.

| Kekuatan | Risiko bagi penyedia | Tindakan dan bukti yang dicari |
|---|---|---|
| Daya tawar pembeli | Procurement meminta pengurangan FTE tanpa membayar integrasi | Bandingkan total biaya per kasus termasuk biaya tim internal klien. |
| Daya tawar pemasok | Kenaikan biaya platform menggerus kontribusi | Minta log pemakaian dan uji pengalihan ke jalur manual. |
| Substitusi | Klien mengambil alih tugas sederhana | Lacak pangsa volume per vendor dan perubahan ruang lingkup. |
| Pendatang baru | Penyedia perangkat lunak menawarkan operasi langsung | Uji siapa yang menyelesaikan kesalahan lintas sistem. |
| Persaingan | Penawaran murah mengabaikan pekerjaan ulang | Bandingkan proposal pada antrean dan definisi keberhasilan yang sama. |

## Business Model Canvas

| Unsur | FTE | Alternatif dengan retainer dan biaya per hasil |
|---|---|---|
| Segmen | Klien dengan kebutuhan kapasitas | Klien dengan kategori kasus terukur |
| Nilai | Ketersediaan staf | Penyelesaian terverifikasi dan penanganan pengecualian |
| Kanal | Tim akun dan antrean | Antrean terintegrasi dengan catatan penyelesaian |
| Hubungan | Evaluasi SLA | Audit bersama dan penyelesaian sengketa |
| Pendapatan | Tarif × FTE tertagih | Biaya tetap + tarif × kasus diterima |
| Sumber daya | Agen, supervisor, perangkat | Agen ahli, integrasi dan sistem pencatatan |
| Aktivitas | Penjadwalan dan pelatihan | Pemeriksaan mutu, eskalasi dan rekonsiliasi |
| Mitra | Rekrutmen dan telekomunikasi | Pemilik proses klien, penyedia platform dan tim data |
| Biaya | Tenaga kerja dan operasional | Tenaga kerja, platform, penggunaan, audit dan pekerjaan ulang |

## Sensitivitas kontrak

Buka [model Excel](Excel/Contract_Model.xlsx) dan ubah sel biru pada Assumptions. Satuan uang adalah juta rupiah per bulan kecuali tarif per kasus. Asumsi 100.000 kasus, 1.000 kasus per FTE, pendapatan Rp10 juta dan biaya tenaga kerja Rp7 juta per FTE. Otomatisasi aktif menambah Rp40 juta dan Rp2.000 per kasus otomatis. Seluruh angka simulasi bersifat hipotetis.

| Perubahan tunggal dari Pilot | Kontribusi sebelum | Sesudah | Mekanisme |
|---|---:|---:|---|
| Penerimaan 95% menjadi 85%, tarif per kasus | 112,5 | 17,5 | Kehilangan 10.000 × Rp9.500 |
| Penerimaan 95% menjadi 85%, retainer | 85 | 35 | Kehilangan 10.000 × Rp5.000 |
| Otomatisasi 20% menjadi 40%, FTE | 10 | −90 | Penurunan tagihan lebih besar dari penghematan |
| Biaya penggunaan Rp2.000 menjadi Rp3.000, tarif per kasus | 112,5 | 92,5 | Tambahan Rp20 juta untuk 20.000 kasus |

Pada tingkat penerimaan 95%, tarif Rp8.316 menutup biaya dan Rp9.895 mempertahankan kontribusi awal Rp150 juta. Ambang itu naik jika payroll belum turun. Jika payroll tetap 100 FTE, biaya menjadi Rp930 juta. Dengan tarif Rp9.500 dan penerimaan 95%, kontribusi menjadi **minus Rp27,5 juta**. Periksa rencana pemindahan staf sebelum menandatangani tarif.

## Prioritas dampak dan upaya

| Dampak / upaya | Ringan | Berat |
|---|---|---|
| Tinggi | Tetapkan ID masalah dan aturan buka ulang sebelum pilot | Integrasikan log lintas kanal dan jalankan dua perhitungan tagihan |
| Lebih rendah untuk keputusan awal | Rapikan katalog istilah | Tunda migrasi seluruh akun dan penyesuaian merek |

Pemilik operasi klien menetapkan kasus valid pada hari 1–30. Supervisor vendor menguji antrean setara pada hari 31–60. Tim keuangan dan mutu menunggu periode buka ulang tujuh hari, lalu meninjau biaya, kontribusi, kepuasan dan kontak ulang pada hari 61–90. Hentikan otomatisasi kasus berisiko bila terjadi kesalahan kritis. Lanjutkan hanya jika biaya klien turun, batas kontribusi terpenuhi, mutu terjaga dan tidak ada kesalahan kritis terbuka.

## Bukti lanjutan

Tidak ada narasumber primer dalam versi ini. Tinjau [protokol wawancara](../05_Primary_Research/Interview_Guide/Guide.md) sebelum memperbarui H1–H7. Temuan sekunder dan syarat yang dapat mengubah keputusan ada di [laporan](../07_Final_Report/Research_Report.md).

## Batas tarif uji coba di Indonesia

Dalam simulasi 100.000 kasus per bulan, otomatisasi 20% dan 95.000 kasus disetujui, tagihan Rp902,5 juta menghemat Rp97,5 juta dibanding kondisi tanpa AI. Dibanding kontrak 80 staf dengan AI, tagihan naik Rp102,5 juta. Biaya layanan kedua skema dengan AI sama, Rp790 juta.

Agar tagihan di bawah Rp800 juta, tarif tertinggi dalam rupiah bulat adalah Rp8.421. Agar kontribusi penyedia setidaknya Rp10 juta, tarif minimum Rp8.422. Pada Rp8.421 tagihan Rp799.995.000, sehingga kontribusi turun Rp5.000. Pada Rp8.422 tagihan Rp800.090.000. Tanpa pembulatan pun, satu titik impas hanya mempertahankan posisi keduanya. Penghematan bersama memerlukan perubahan biaya atau hasil layanan.

Ambang penutup biaya adalah Rp8.316 dan ambang untuk mempertahankan kontribusi sebelum AI Rp150 juta adalah Rp9.895. Periksa biaya transisi dan pekerjaan ulang sebelum menyepakati tarif. Masa tunggu tujuh hari merupakan usulan. Keluhan yang sama dibuka kembali, sedangkan permintaan berbeda pada pesanan yang sama dapat menjadi tugas terpisah.

[Data empat skenario](Python/pricing_thresholds.csv) dihasilkan dengan `python 04_Analysis/Python/pricing_thresholds.py` dari nilai tersimpan Summary C6:F19 dalam Contract_Model.xlsx. Kolom selisih memakai tagihan per kasus dikurangi pembanding. Tarif dinyatakan per kasus yang disetujui, nilai lain per bulan. Batas kontribusi skema staf memakai biaya yang sama untuk kedua opsi di setiap skenario.

# Dashboard BPO

Buka [dashboard interaktif](https://bpo-ai-research.vercel.app/dashboard) atau [simulator kontrak](https://bpo-ai-research.vercel.app/dashboard#simulator). Untuk penggunaan offline, unduh [Dashboard.html](Dashboard.html) lalu buka di browser.

1. Performance membandingkan pertumbuhan dan margin menurut tahun fiskal. N/A menunjukkan nilai yang tidak bisa dihitung.
2. AI evidence menyaring 18 kegiatan menurut pasar. Tautan pada nama kegiatan menuju publikasi asal.
3. Contract simulator menghitung kontribusi pada 100.000 kasus per bulan. Otomatisasi 0% menonaktifkan biaya platform. Penerimaan 0% tidak memiliki tarif impas berbasis hasil.

4. [Headcount](https://bpo-ai-research.vercel.app/dashboard#headcount) membandingkan pertumbuhan pendapatan per karyawan dengan jumlah akhir tahun dan estimasi rata-rata dua titik. Pilih perusahaan dan tahun buku.

## Power BI

Pada halaman Performance, ClosingGrowth dan TwoPointGrowth membandingkan kedua metode per perusahaan dan tahun. Hasil kosong jika jumlah karyawan tidak lengkap.

Buka [BPO.pbip](Power_BI/BPO.pbip) bersama folder BPO.Report dan BPO.SemanticModel di Power BI Desktop yang mendukung PBIP dan PBIR. Lakukan Refresh untuk memuat tabel tertanam jika tampilan awal kosong. Model memakai tiga tabel independen, masing-masing untuk satu halaman. Tidak ada koneksi ke layanan eksternal.

- Group performance memakai rata-rata sederhana margin ketika beberapa tahun dipilih. Pilih satu FY untuk hasil tahunan.
- AI reporting menghitung kegiatan per tahap. Filter negara berlaku hanya untuk tabel Evidence.
- Illustrative contracts membandingkan empat skenario tetap. Pilih satu skenario agar rata-rata lintas skenario tidak terbaca sebagai hasil individual. Untuk mengubah parameter gunakan HTML atau Excel.

Dari folder utama jalankan `python 06_Visualization/dashboard.py` dan `python 06_Visualization/Power_BI/build.py` untuk membangun ulang dari CSV. Simpan salinan perubahan manual sebelum menjalankan generator. Skenario bawaan mengikuti angka awal Excel. Perubahan sel di Excel tidak otomatis mengubah dashboard.

Skema Microsoft untuk 17 berkas definisi laporan dan properti telah diperiksa. File pembuka, model BIM, eksekusi M dan hasil visual belum diuji di Power BI Desktop. Referensi struktur tersedia di [report folder](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report) dan [semantic model folder](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset).

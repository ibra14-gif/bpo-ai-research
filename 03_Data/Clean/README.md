# Day 8 — Panduan dataset bersih

29 Desember 2026 · [Audit Day 7](../Data_Gap_Report_Day_7.md) · [Skrip pembersihan](../../04_Analysis/Python/clean_day8.py)

Gunakan **financial_panel** untuk analisis perusahaan per tahun. Tabel ini sudah memuat jumlah catatan AI. Jika analisis memerlukan rincian kegiatan, kelompokkan kegiatan berdasarkan `financial_key` sebelum menggabungkannya dengan nilai keuangan.

| Tabel | Baris | Kunci unik | Isi satu baris |
|---|---:|---|---|
| [financial_panel](financial_panel.csv) | 30 | financial_key | Satu grup dan tahun fiskal, gabungan dua tabel keuangan Day 4–5 |
| [ai_events](ai_events.csv) | 18 | event_id | Satu kegiatan yang dilaporkan, termasuk peluncuran dan pilot |
| [ai_outcomes](ai_outcomes.csv) | 25 | metric_id | Satu ukuran atau komitmen terkait event_id |
| [client_satisfaction](client_satisfaction.csv) | 16 | research_id | Satu indikator untuk populasi dan periode tertentu |
| [replacement_cases](replacement_cases.csv) | 9 | case_id | Satu kasus, dengan event_id jika tersedia |
| [workforce_outcomes](workforce_outcomes.csv) | 7 | id | Satu hasil survei atau ekspektasi tenaga kerja |
| [sources](sources.csv) | 40 | source_id | Satu ID dari gabungan register AI dan Day 6 |

## Aturan impor

CSV menggunakan UTF-8, pemisah koma, tanda kutip ganda dan titik desimal. Baca sel kosong sebagai SQL NULL. Simpan ID, kode mata uang dan label periode sebagai teks. Gunakan DATE untuk `fiscal_end`, INTEGER untuk tahun tunggal dan hitungan, BIGINT untuk nilai uang dalam unit penuh, serta desimal untuk rasio. Baca `full_vendor_replacement_confirmed` sebagai boolean eksplisit.

### Keuangan

- `revenue`, `operating_income`, `net_income` dan `revenue_per_employee` memakai `currency`. Pisahkan EUR dan USD. Tahun fiskal Concentrix berakhir November. Gunakan `fiscal_end` untuk penyelarasan tanggal.
- `operating_margin` dan `revenue_growth` berupa pecahan. Lima baris FY2020 memiliki `growth_status=no_prior_year` karena FY2019 di luar cakupan.
- `headcount_basis` membedakan angka yang dilaporkan tanpa penanda perkiraan (reported), perkiraan (approximate) dan batas bawah (lower_bound). Untuk Genpact 2025 dan TTEC 2023, gunakan `employee_lower_bound` hanya sebagai batas. Rasio per pekerja kosong dan `rpe_status=excluded_lower_bound`.
- `acquisition_note` menandai perubahan cakupan yang dicatat pada Day 4. `impairment_usd` berasal dari catatan berbahasa Indonesia dalam juta USD, dikonversi ke USD penuh. Beban telah masuk laba operasi. Kolom kosong berarti catatan tidak merinci kejadian tersebut.
- `ai_services_revenue_usd` mencatat penjualan layanan AI TaskUs FY2023–2025. Nilai ini bagian dari pendapatan grup. Kolom `ai_services_status=not_in_dataset` menunjukkan data tidak tersedia.

### Kegiatan, kasus dan sumber

- `ai_records` menghitung kegiatan berdasarkan `report_year`. Ada 9 baris dengan kegiatan dan 21 dengan `ai_coverage=no_record`. Penggunaan AI pada 21 baris tersebut belum diketahui.
- `link_status` memisahkan 13 kegiatan terkait panel, empat di luar sampel grup dan satu di luar periode. Tahun implementasi hanya diketahui untuk AI017. Gunakan `implementation_year` dan `measurement_year` sesuai fungsi masing-masing.
- `value_unit=fraction` berarti 0,20 dibaca 20%. Pertahankan `unit`, `qualifier`, `upper_value` dan `status` saat membandingkan angka. Bedakan batas atas, rentang, realisasi dan rencana. AI014 dan AI017 memuat ringkasan yang juga tercatat pada M022 dan M023.
- Periode survei lintas tahun seperti 2024/25 disimpan utuh dengan `start_year` 2024 dan `end_year` 2025. Jangan menggandakan observasi ke dua tahun. Nilai R15 tidak dipublikasikan dalam sumber yang dicatat. Periksa `sample_status` sebelum pembobotan.
- `shared_metric_id` menghubungkan R13 dan R14 ke M008 dan M009. Gunakan satu tabel saja untuk menghitung perubahan CSAT. `confirmation_status=unconfirmed` menunjukkan bukti penggantian penuh belum cukup.
- Hubungkan lima tabel nonkeuangan ke `sources` lewat `source_id` masing-masing. Sumber suatu hasil dapat berbeda dari sumber kegiatan. Kolom `day6_title` mempertahankan judul dari register kedua. Rujukan keuangan tetap di panel melalui URL dan detail halaman.

## Uji penggabungan dan reproduksi

Uji SQLite pada data saat ini menghasilkan 34 baris saat panel langsung digabung dengan kegiatan melalui LEFT JOIN. Empat pasangan grup–tahun masing-masing memiliki dua kegiatan. Setelah agregasi, jumlahnya kembali 30. Total kontrol lintas tahun tetap EUR 49.835.000.000 (6 baris) dan USD 88.392.520.000 (24 baris). Angka ini hanya untuk memeriksa penggandaan data.

Dari akar proyek jalankan `python 04_Analysis/Python/clean_day8.py` dengan Python 3.10 atau lebih baru. Skrip memanggil audit Day 7, membaca Raw dan Processed, memeriksa kunci, jumlah dan isi baris, lalu mengganti tujuh CSV di folder ini. Perbarui aturan cakupan saat menambah tahun atau sumber. Simpan koreksi pada input agar tidak hilang saat menjalankan ulang.

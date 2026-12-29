# Kinerja keuangan penyedia BPO, FY2020–2025

29 Desember 2026 · [Workbook](../03_Data/Processed/BPO_Financial_Performance.xlsx) · [Input](../03_Data/Raw/company_financial_inputs.csv) · [CSV analisis](../03_Data/Processed/company_financial_performance.csv)

## Temuan awal

TaskUs mencatat pertumbuhan pendapatan tertinggi pada FY2025 di antara lima grup (18,95%). Genpact mencatat margin operasi tertinggi (14,77%). Concentrix mengalami pertumbuhan pendapatan 2,15% tetapi membukukan rugi operasi. Penurunan nilai aset memengaruhi hasil Concentrix dan TTEC. Selisih kinerja ini belum mengidentifikasi pengaruh AI.

| Grup | Valuta | Pendapatan (juta) | Pertumbuhan | Laba operasi (juta) | Margin operasi | Laba bersih grup (juta) |
|---|---|---:|---:|---:|---:|---:|
| [TP](https://www.tp.com/media/p54drfbe/2025-annual-results-consolidated-financial-statements.pdf#page=4) | EUR | 10.209 | −0,69% | 1.055 | 10,33% | 497 |
| [Concentrix](https://www.sec.gov/Archives/edgar/data/1803599/000180359926000027/cnxc-20251130.htm) | USD | 9.825,771 | 2,15% | −918,183 | −9,34% | −1.278,924 |
| [Genpact](https://www.sec.gov/Archives/edgar/data/1398659/000139865926000004/g-20251231.htm) | USD | 5.079,879 | 6,56% | 750,207 | 14,77% | 552,494 |
| [TTEC](https://www.sec.gov/Archives/edgar/data/1013880/000110465926020532/ttec-20251231x10k.htm) | USD | 2.136,899 | −3,20% | −117,145 | −5,48% | −185,072 |
| [TaskUs](https://www.sec.gov/Archives/edgar/data/1829864/000182986426000012/task-20251231.htm) | USD | 1.183,547 | 18,95% | 140,626 | 11,88% | 102,275 |

Concentrix melaporkan beban penurunan nilai USD 1.527,726 juta dan TTEC USD 207,367 juta pada FY2025. Keduanya sudah masuk dalam laba operasi di atas. Jangan mengurangkan beban itu dua kali. Untuk perbandingan tahun 2023–2024, periksa pula perubahan cakupan akibat Majorel di TP dan Webhelp di Concentrix.

## Definisi data

- Satu baris mewakili satu grup dan tahun. Terdapat 30 pasangan unik. Concentrix menutup tahun pada 30 November, sementara grup lain pada 31 Desember.
- CSV menyimpan nilai mata uang penuh dan rasio desimal. Workbook menyajikan laporan dalam juta, sedangkan pendapatan per pekerja tetap dalam unit penuh. Pertahankan mata uang asli saat membandingkan tren. Konversi kurs diperlukan sebelum menjumlahkan nilai EUR dan USD.
- Laba bersih adalah hasil konsolidasi sebelum alokasi kepada pemilik nonpengendali. Gunakan laba operasi yang dilaporkan. Transaksi, penurunan nilai dan beda standar IFRS serta US GAAP dapat memengaruhi keterbandingan.
- Pertumbuhan tahunan memakai perubahan relatif pendapatan dengan basis tahun sebelumnya. FY2020 kosong karena FY2019 di luar periode. Margin operasi membagi laba operasi dengan pendapatan.
- Jumlah pekerja akhir tahun menjadi penyebut untuk 28 rasio pendapatan per pekerja. Tanda ~ menunjukkan perkiraan dan = menunjukkan angka yang disajikan langsung. Tanda > menunjukkan batas bawah eksklusif, yaitu TTEC 2023 (60.000) dan Genpact 2025 (146.500). Kedua batas disimpan di employee_lower_bound pada CSV. Nilai employee_count serta rasio terkait dikosongkan. Angka pekerja akhir tahun bukan rata-rata FTE.
- Kolom source_url dan workforce_url merujuk ke laporan untuk nilai keuangan dan tenaga kerja. Laporan FY2022 dan FY2025 Amerika Serikat masing-masing memuat tiga tahun. Genpact menyajikan urutan tahun dari lama ke baru. Salinan laporan tahunan digunakan untuk sejumlah data tenaga kerja. CSV adalah potret data pada tanggal pengumpulan.
- E048–E057 merekam pendapatan dan laba operasi 2025. E058–E059 merekam penurunan nilai. Seluruh observasi tahunan tetap ada di dataset. Tidak ada penghitungan ganda atas margin dan pertumbuhan sebagai temuan baru.

## AI dan batas atribusi

[TaskUs, catatan pendapatan hlm. 75](https://www.sec.gov/Archives/edgar/data/1829864/000182986426000012/task-20251231.htm) memisahkan pendapatan AI Services sebesar USD 131,680 juta (2023), 135,107 juta (2024) dan 214,218 juta (2025). Layanan ini mencakup dukungan data bagi klien. Kenaikan penjualan layanan AI tidak membuktikan otomatisasi internal. [TP, hlm. 13](https://www.tp.com/media/p54drfbe/2025-annual-results-consolidated-financial-statements.pdf#page=13) menyebut pembayaran tunai USD 19,2 juta untuk akuisisi Agents Only. Nilai akuisisi, penjualan layanan, peluncuran produk dan pemakaian internal harus dianalisis terpisah. Belum ditemukan seri belanja AI tahunan yang setara untuk lima perusahaan.

## Ketersediaan data Indonesia

Seri publik terpisah yang mencakup seluruh indikator 2020–2025 belum ditemukan untuk lima kandidat berikut. Tidak ada nilai lokal yang diganti dengan angka grup atau nol.

| Kandidat | Penelusuran | Kebutuhan lanjutan |
|---|---|---|
| Infomedia Nusantara | [Telkom 20-F](https://www.sec.gov/Archives/edgar/data/1001807/000110465926062051/tmb-20251231x20f.htm) | Pisahkan aset anak usaha dari pendapatan dan laba. |
| MitraComm Ekasarana | [Profil badan usaha](https://mitracomm.com/) | Laporan entitas yang memisahkan layanan proses bisnis dan kanal pembayaran. |
| VADS Indonesia | [Laporan Telekom Malaysia](https://tm.com.my/iar2025/template/pdf/TM_FR2025.pdf#page=120) | Laba rugi dan tenaga kerja khusus Indonesia. |
| Transcosmos Indonesia | [Laporan grup](https://www.trans-cosmos.co.jp/english/ir/library/pdf/2025/inte20251007.pdf#page=36) | Rincian entitas lokal dan periode fiskal yang konsisten. |
| TP Indonesia | [Operasi Indonesia](https://www.tp.com/en-id/locations/indonesia/) | Data lokal yang dapat dipisahkan dari konsolidasi internasional. |

## Langkah selanjutnya

Untuk Day 5, pisahkan tahun pengumuman, uji coba dan penerapan produksi. Catat unit layanan, populasi pengguna, sumber, nilai sebelum dan sesudah serta apakah bukti berasal dari vendor atau klien. Gunakan catatan tersebut untuk menguji H1 tanpa mengabaikan akuisisi, kurs dan perubahan komposisi layanan.

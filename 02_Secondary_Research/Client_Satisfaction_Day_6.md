# Day 6 — Kepuasan klien dan perubahan layanan

29 Desember 2026 · [Workbook](../03_Data/Processed/Client_Satisfaction_and_Cases.xlsx) · [Register sumber](../03_Data/Raw/day6_sources.csv)

## Apa yang dapat disimpulkan?

**Pencapaian SLA belum menjamin masalah operasional selesai.** Dalam [survei ISG, hlm. 11](https://isg-one.com/docs/default-source/default-document-library/state-of-bpo-report-2026.pdf#page=11), 52% dari 250 pengambil keputusan menyetujui bahwa penyedia memenuhi SLA tetapi masalah tetap terjadi. Angka ini tidak mengukur ketidakpuasan. Saat meninjau kontrak, mintalah data kontak ulang, penyelesaian pada kontak pertama dan eskalasi selain waktu penanganan.

**Perubahan staf belum membuktikan bahwa klien menghentikan kontrak BPO.** Dari sembilan kasus, belum ada yang sekaligus mengidentifikasi vendor lama, cakupan kontrak yang dihentikan, tanggal efektif dan pengalihan penuh proses tersebut kepada AI. Sampel sengaja mencakup peluncuran, uji coba, pembatalan dan satu pembanding tanpa AI. Jangan menafsirkan hasilnya sebagai estimasi frekuensi penggantian vendor.

## Membaca kepuasan tanpa mencampur populasi

| Observasi | Interpretasi |
|---|---|
| R01–R02 | [Deloitte, hlm. 14](https://www.deloitte.com/content/dam/assets-shared/docs/services/consulting/2025/global-outsourcing-survey-2024.pdf#page=14) menunjukkan selisih 17 poin persentase antara pengguna managed/operate dan kelompok lain (88% dan 71%). Profil dan ukuran kedua kelompok tidak dirinci pada grafik. |
| R03 | [TP, laporan 2024](https://www.tp.com/media/ym0pt3df/tp_integrated_report_2024.pdf#page=8) melaporkan kepuasan klien 82%. Ini hasil survei perusahaan. Tidak tersedia dasar untuk menyimpulkan posisi TP di pasar Indonesia. |
| R04–R09 | [Whitelane 2025/26](https://whitelane.com/europe-2025-2026/) melaporkan skor kepuasan rata-rata layanan TI 76%. Sebanyak 70% relasi layanan TI dan 61% relasi cloud dinilai puas atau sangat puas. Skor dan proporsi menjawab pertanyaan berbeda. Jangan gabungkan data negara dengan agregat Eropa. |
| R10–R12 | [Genpact](https://www.genpact.com/content/dam/genpact/web/insight/documents/sustainibility-report.pdf.coredownload.inline.pdf#page=64) melaporkan NPS+ naik dari 60 ke 63. Skala khusus ini tidak bisa dipakai untuk menyusun peringkat langsung dengan [Customer NPS TaskUs](https://ir.taskus.com/static-files/0feaf378-dcd7-4828-87a8-4d51f50e8c7f#page=7) sebesar 71. Keduanya dalam poin. |
| R13–R14 | CSAT pengguna akhir pada satu klien energi naik 9,8 poin persentase. Angka ini sudah tercantum sebagai E069 dan E070. Tidak dihitung ulang. |
| R15 | [Telkom](https://www.telkom.co.id/sites/berita/id_ID/news/infomedia-dinobatkan-sebagai-customer-experience-management-services-company-of-the-year-2024-2586) menyebut survei NPS, CSI dan CLI Infomedia, tanpa menerbitkan angka dalam rilis. Kolom nilai tetap kosong. |
| R16 | Persetujuan terhadap pernyataan tentang SLA di ISG dipisahkan dari tingkat kepuasan. |

## Peran manusia setelah penerapan AI

[Gartner, Juli–Agustus 2026](https://www.gartner.com/en/newsroom/press-releases/2026-11-05-gartner-survey-finds-21-percent-of-service-and-support-leaders-have-reduced-human-agent-headcount-because-of-ai) menyurvei 275 pimpinan layanan. Sebanyak 21% melaporkan pengurangan agen karena AI. Penurunan rata-rata 16,7% dalam 18 bulan sebelumnya hanya berlaku bagi organisasi yang memang mengurangi agen. Sebanyak 7% responden melaporkan perekrutan kembali dan 11% merencanakannya dalam 18 bulan mendatang. Sebanyak 71% mengalihkan agen ke peran lain. Respons dapat beririsan. Jangan menghitung 7 dibagi 21 sebagai peluang perekrutan ulang.

- **C01, Commonwealth Bank.** [Pengumuman Juli](https://www.abc.net.au/news/2025-07-29/commonwealth-bank-says-ai-behind-dozens-of-job-cuts/105586312) diikuti [pembatalan pada Agustus 2025](https://www.abc.net.au/news/2025-08-21/cba-backtracks-on-ai-job-cuts-as-chatbot-lifts-call-volumes/105679492). Pekerja pada 45 posisi diberi pilihan bertahan, berpindah tugas atau keluar. Jumlah orang yang kembali bekerja tidak diketahui.
- **C02, Klarna.** [Fortune](https://fortune.com/2025/05/09/klarna-ai-humans-return-on-investment/) melaporkan percobaan dengan dua agen lepas setelah CEO menyoroti risiko mutu. [Form 20-F](https://www.sec.gov/Archives/edgar/data/2003292/000200329226000007/klar-20251231.htm) tetap mencatat 80% chat FY2025 ditangani AI. Penguatan kanal manusia dan penggunaan AI berlangsung bersamaan.
- **C03, McDonald’s.** [CBS](https://www.cbsnews.com/news/mcdonalds-ends-ai-drive-thru-ordering/) melaporkan berakhirnya pilot pemesanan suara di AS. IBM merupakan mitra teknologi. Kerja sama lain berlanjut.
- **C04–C06.** MoneyLion, klien energi Concentrix dan [Zalando](https://www.tp.com/media/tywjz5zr/zalando-case-study-innovative-multilingual-buyer-support.pdf#page=7) menunjukkan penggunaan teknologi pendukung agen. Bedakan dampak per kanal dan lokasi. Pada Zalando, waktu penanganan agen baru di Albania turun dari 396 ke 354 detik, sedangkan penghematan pelatihan meliputi empat negara.
- **C07–C08.** Klaim operasional Infomedia dan peluncuran Transcosmos Indonesia belum menyediakan ukuran kepuasan klien nasional.
- **C09, TSB.** [FCA](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings) mendokumentasikan gangguan migrasi TI tahun 2018 dan sanksi pada 2022. Pembanding historis untuk tata kelola ini harus dikeluarkan dari analisis kegagalan AI.

## Implikasi bagi hipotesis

[ISG, hlm. 13](https://isg-one.com/docs/default-source/default-document-library/state-of-bpo-report-2026.pdf#page=13) mencatat 64% pembeli mengharapkan volume kerja bertambah hingga akhir 2027, sementara 40% mengharapkan kenaikan staf alih daya. Selisih 24 poin persentase membandingkan ekspektasi responden. Angka itu tidak dapat dijadikan asumsi kenaikan produktivitas 24%.

| Hipotesis | Data yang masih dibutuhkan |
|---|---|
| H1 dan H2 | Bandingkan perubahan kasus per jam, jam kerja aktual dan kontak ulang untuk tim yang sama. |
| H3 dan H6 | Dapatkan tarif, kapasitas minimum, mutu dan margin kontrak berbasis tenaga kerja serta hasil. |
| H4 | Periksa bukti perubahan kontrak, lingkup layanan dan keputusan klien sebelum mengklasifikasikan insourcing. |
| H5 dan H7 | Ukur kualitas eskalasi, kepuasan pembeli dan penyelesaian kasus pada kontrak yang sama. |

## File dan aturan pengolahan

- [Kepuasan dan indikator layanan](../03_Data/Processed/client_satisfaction.csv) berisi 16 baris, termasuk satu catatan ketiadaan angka Indonesia. Gunakan research_id sebagai kunci. satisfaction_rate hanya terisi untuk proporsi. Gunakan value bersama unit dan respondent_type untuk ukuran lain. survey_year dapat berupa edisi lintas tahun.
- [Kasus](../03_Data/Processed/ai_replacement_cases.csv) berisi sembilan baris. case_id adalah kunci. reference_year merujuk peristiwa atau tahun pengungkapan. previous_bpo_provider menyebut penyedia yang diketahui menangani tugas, tanpa menyiratkan hubungan berakhir. Nilai false pada full_vendor_replacement_confirmed berarti belum terbukti. event_id mengacu ke data Day 5 bila tersedia.
- [Tenaga kerja](../03_Data/Processed/workforce_outcomes.csv) berisi tujuh indikator dari dua survei. Pisahkan data aktual, rencana dan ekspektasi. Persentase disimpan sebagai desimal.
- E071–E080 menambah sepuluh indikator ke matriks. Target 80 adalah sasaran pencatatan, bukan ukuran jumlah studi independen. Kategori AI Replacement Cases mencakup perubahan staf dan pembatalan. Seluruh hipotesis tetap terbuka.

Prioritas Day 7 adalah menguji keunikan kunci, konsistensi satuan, kekosongan data dan hubungan antarfile sebelum analisis statistik.

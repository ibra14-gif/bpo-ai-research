# Adopsi AI dalam operasi BPO

29 Desember 2026 · [Workbook](../03_Data/Processed/BPO_AI_Adoption.xlsx) · [Register sumber](../03_Data/Raw/ai_source_register.csv)

## Kesimpulan untuk analisis

Bukti paling rinci dalam sampel ini berasal dari dukungan agen. Pada [kasus MoneyLion](https://www.taskus.com/insights/moneylion-teammates-leverage-assist-ai-boost-customer-support-kpis/), TaskUs melaporkan pemakaian AssistAI oleh 300 orang dan penurunan waktu penanganan rata-rata 5% dalam 30 hari pertama. Angka lanjutan 10% untuk chat dan 20% untuk suara memiliki cakupan berbeda. Jangan menjumlahkannya atau menganggapnya kenaikan produktivitas grup.

Pada [uji coba iX Hero](https://www.concentrix.com/about/news/concentrix-launches-ix-hero-agentic-ai-apps/), Concentrix melaporkan skor kepuasan pelanggan sebuah perusahaan energi naik dari 72% menjadi 81,8%. Perubahannya 9,8 poin persentase. Angka penurunan waktu panggilan hingga 22% berasal dari pilot lain. Menggabungkan keduanya sebagai hasil satu klien akan melebihkan bukti untuk H5.

[TP](https://www.tp.com/media/eafb2kty/tp-presentation-q3-2025-ev-def.pdf#page=11) melaporkan sedikitnya 190 klien untuk Assist pada 2025. [TTEC](https://investors.ttec.com/news-releases/news-release-details/ttec-sets-new-standard-ai-driven-frontline-performance-ttec/) melaporkan dukungan bagi sedikitnya 25.000 agen pada 2026. Angka ini mengukur jangkauan pada unit berbeda. Tidak ada dasar untuk membandingkan tingkat otomatisasi kedua perusahaan dari dua angka ini.

## Apa yang dilaporkan lima grup?

| Grup | Bukti | Batas kesimpulan |
|---|---|---|
| TP | [Program awal GenAI](https://www.tp.com/en-us/insights-list/press-releases/tp-expands-microsoft-partnership-to-launch-tp-genai-a-generative-ai-platform-to-make-enterprises-more-efficient-and-human-centric/) dan cakupan Assist. Akuisisi Agents Only dicatat pada AI003. | Komitmen cloud USD 185 juta mencakup beberapa tahun. Pembayaran tunai akuisisi USD 19,2 juta adalah transaksi terpisah. |
| Concentrix | iX Hello pada 2024 dan pilot iX Hero pada 2025. | Hasil klien tidak mengukur penghematan vendor secara konsolidasi. |
| Genpact | [AP Suite](https://media.genpact.com/2025-06-24-Genpact-Advances-AI-Innovation-with-Agentic-Accounts-Payable-Solutions) menangani faktur dan pengecualian pembayaran. Agen AI internal dicatat terpisah. | Contoh proses back office. Jangan pindahkan hasilnya ke layanan suara. |
| TTEC | [Kemitraan Zendesk](https://investors.ttec.com/node/18966/pdf#page=1), penawaran Engage dan pemakaian RealSkill serta Perform. | Hasil pelatihan yang dilaporkan Februari 2026 tidak dipasangkan dengan FY2025. |
| TaskUs | TaskGPT, pemakaian internal dan [AssistAI di MoneyLion](https://taskus.com/press-release/taskus-elevates-the-customer-experience-with-the-launch-of-assistai-powered-by-taskgpt/). | Pendapatan AI Services di panel mengukur penjualan jasa, termasuk dukungan data AI. Tidak mengukur biaya AI atau penghematan tenaga kerja. |

## Indonesia

- **Infomedia** melaporkan kenaikan produktivitas hingga 20% dan trafik hingga 30% dengan SDM tetap. S17 membahas gabungan otomasi, AI dan analitik. Efek khusus AI belum terpisah.
- **[TP Indonesia](https://www.tp.com/en-id/insights-list/press-releases/tp-in-indonesia-launches-tpai-fab-driving-the-future-of-intelligent-human-centered-operations/)** memperkenalkan TP.ai FAB di Jakarta pada Desember 2025. Demo rekomendasi untuk telesales dan collection memberi bahan wawancara. Belum ada hasil lokal yang sebanding dengan angka global.
- **[Transcosmos Indonesia](https://trans-cosmos.co.id/en/news-room/transcosmos-indonesia-launches-generative-ai-chatbot-setting-a-new-standard-for-ai-powered-customer-experience)** meluncurkan trans-AI Chat dengan eskalasi ke agen manusia. [Rilis grup](https://www.prnewswire.com/news-releases/transcosmos-launches-trans-ai-chat-a-generative-ai-chatbot-in-indonesia-302871869.html) mencatat tahun 2026. Kedua rilis mewakili satu peluncuran.
- **[VADS](https://www.vads.co.id/berita/cara-vads-indonesia-membantu-bisnis-anda-memberikan-layanan-pelanggan-247/) dan [MitraComm](https://mbps.mitracomm.com/)** tetap ada dalam register. Deskripsi chatbot umum atau layanan digital belum cukup untuk menentukan jenis AI dan tahap penerapan. Keduanya tidak masuk hitungan.

## Cara memakai dataset

| File | Unit dan kunci |
|---|---|
| [Inisiatif](../03_Data/Processed/ai_adoption_implementation.csv) | 18 catatan dengan event_id unik. Tahap mencakup peluncuran, pilot, produksi klien, penggunaan internal, penawaran, kemitraan dan akuisisi. Satu produk dapat muncul di lebih dari satu tahap. |
| [Indikator](../03_Data/Processed/ai_outcomes.csv) | 25 ukuran dengan metric_id unik. Hubungkan melalui event_id. Baca qualifier untuk membedakan batas, rentang, angka sebelum dan sesudah. Setiap sumber dapat ditelusuri melalui source_id. |
| [Panel gabungan](../03_Data/Processed/ai_financial_panel.csv) | 30 pasangan unik company_id dan fiscal_year. Nilai pendapatan dalam mata uang penuh. ai_revenue_usd hanya tersedia untuk TaskUs 2023–2025. |
| [Matriks bukti](../03_Data/Evidence_Matrix/BPO_Research_Evidence_Matrix.xlsx) | E060–E070 adalah 11 indikator pilihan. E069 dan E070 merupakan pasangan sebelum dan sesudah dalam satu kasus. Infomedia dan Klarna sudah tercatat sebelumnya. |

**Waktu.** report_year adalah tahun pengungkapan atau tahun fiskal terkait. implementation_year diisi hanya jika sumber menyatakan awal operasi. measurement_year dapat kosong walau rilis memiliki tanggal. country menandai cakupan bukti, dengan Global untuk grup atau kasus tanpa lokasi spesifik. Ini bukan negara kantor pusat.

**TaskUs 2025.** Pada 27 Februari 2025, TaskUs [meluncurkan layanan konsultasi AI agentik](https://ir.taskus.com/news-releases/news-release-details/taskus-launches-agentic-ai-consulting-practice-lead-businesses/). Catatan AI018 (S52) menunjukkan penawaran untuk klien. Sumber ini tidak menetapkan tahun mulai penggunaan internal atau hasil operasional.

**Penggabungan.** Tiga belas catatan terhubung ke sembilan pasangan grup dan tahun. Lima sisanya mencakup operasi lokal, pembanding Klarna, serta TTEC tahun 2026. Gunakan panel satu baris per grup dan tahun untuk menghitung pendapatan. Menggabungkan indikator mentah langsung ke nilai keuangan dapat menggandakan pendapatan. Concentrix menutup FY pada November.

**Nilai kosong.** Angka 0 di ai_records berarti belum ada catatan dalam koleksi ini. Kolom automation_rate sengaja kosong karena pangsa chat yang ditangani AI tidak menjelaskan jumlah kasus yang tuntas tanpa bantuan manusia. cost_savings hanya tersedia untuk estimasi klien Klarna. productivity_change Infomedia adalah batas atas. Persentase CSV ditulis sebagai desimal dan penurunan sebagai besaran positif.

## Implikasi untuk hipotesis

- **H1 dan H2.** Waktu penanganan dan trafik dapat berubah tanpa perubahan jumlah pekerja. Cari jam kerja per kasus selesai dan tingkat kontak ulang pada periode yang sama.
- **H3 dan H6.** Dibutuhkan data kontrak tentang tarif per FTE, volume minimum dan harga per hasil. Pengumuman AI tidak menjelaskan struktur tarif.
- **H4.** Klarna menjadi pembanding sisi klien. Konfirmasi perubahan kontrak vendor sebelum menyimpulkan adanya penggantian BPO.
- **H5 dan H7.** Prioritaskan data kepuasan pengguna, eskalasi manusia, kesalahan dan kepuasan pembeli BPO secara terpisah. Carilah pasangan metrik pada klien, kanal dan periode yang sama.

Belum ada dasar untuk menyimpulkan pengaruh kausal AI terhadap margin. Sampel tidak mencakup semua pengumuman historis dan lebih banyak memuat laporan vendor pada tahun-tahun terakhir.

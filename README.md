# Who captures the value of AI in outsourcing?

**Ibrahim · Independent Research**
Business process outsourcing in Indonesia and five global providers · FY2020–25

[Live portfolio](https://bpo-ai-research.vercel.app/) · [Interactive dashboard](https://bpo-ai-research.vercel.app/dashboard) · [Try the pricing simulator](https://bpo-ai-research.vercel.app/dashboard#simulator)

[Executive brief](07_Final_Report/Executive_Summary.pdf) · [Full report](07_Final_Report/Research_Report.pdf) · [Eight-page overview](09_LinkedIn_Content/Post_01_AI_Savings/Ready_EN/Who_captures_the_value_of_AI.pdf) · [Versi Indonesia](09_LinkedIn_Content/Post_01_AI_Savings/Ready_ID/Siapa_yang_Menikmati_Penghematan_AI.pdf) · [Executive slides](08_Presentation/Executive_Deck.pptx)

TaskUs · Revenue per employee · 7.15% or 2.42%? · [English PDF](09_LinkedIn_Content/Post_02_TaskUs/Ready_EN/TaskUs_Revenue_per_Employee.pdf) · [PDF Bahasa Indonesia](09_LinkedIn_Content/Post_02_TaskUs/Ready_ID/TaskUs_Pendapatan_per_Karyawan.pdf)

TaskUs · Faster service, more follow-ups? · [English PDF](09_LinkedIn_Content/Post_03_AI_Adoption/Ready_EN/What_Counts_as_AI_Adoption.pdf) · [PDF Bahasa Indonesia](09_LinkedIn_Content/Post_03_AI_Adoption/Ready_ID/Kapan_AI_Disebut_Sudah_Digunakan.pdf)

Customer service · One parcel. Two calls. Should both be billed? · [English PDF](09_LinkedIn_Content/Post_04_Repeat_Calls/Ready_EN/Two_Calls_One_Parcel.pdf) · [PDF Bahasa Indonesia](09_LinkedIn_Content/Post_04_Repeat_Calls/Ready_ID/Dua_Telepon_Satu_Paket.pdf)

Indonesia pilot · Same work, two prices · [English PDF](09_LinkedIn_Content/Post_05_Indonesia_Pilot/Ready_EN/Two_Invoices_One_Payment.pdf) · [PDF Bahasa Indonesia](09_LinkedIn_Content/Post_05_Indonesia_Pilot/Ready_ID/Dua_Tagihan_Satu_Pembayaran.pdf)

[Pricing thresholds (CSV)](04_Analysis/Python/pricing_thresholds.csv) · [Rebuild from Excel](04_Analysis/Python/pricing_thresholds.py)

At 95,000 accepted cases, the illustrative IDR 902.5M invoice exceeds staffing with AI by IDR 102.5M but saves IDR 97.5M versus manual staffing. With the same delivery cost and volume, a price change alone cannot improve both parties’ finances.

[AI activity register (Excel)](03_Data/Processed/BPO_AI_Adoption.xlsx) · [Explore the evidence](https://bpo-ai-research.vercel.app/dashboard#evidence)

[Compare headcount methods](https://bpo-ai-research.vercel.app/dashboard#headcount) · [Sensitivity data](04_Analysis/SQL/results/headcount_sensitivity.csv)

TaskUs FY2025 revenue per employee grew 7.15% using year-end headcount and 2.42% using the mean of two consecutive year-end counts. The latter approximates annual staffing. Monthly staffing data were unavailable.

## The pricing question

What happens when a contact center automates 20% of its cases but still charges for staffing capacity? In a hypothetical contract for 100,000 cases per month, the buyer saves **IDR 200 million**. The provider saves **IDR 60 million** after AI costs.

| Monthly amounts in IDR millions | Manual service | 20% automated |
|---|---:|---:|
| Client invoice | 1,000 | 800 |
| Delivery costs | 850 | 790 |
| Provider contribution | 150 | 10 |

These figures assume the buyer can immediately reduce its staffing order and the supplier can release capacity. The [Excel model](04_Analysis/Excel/Contract_Model.xlsx) also compares a fee per accepted resolution with a retainer plus a variable fee. The [pilot proposal](04_Analysis/Business_Analysis.md) explains how to test both offers against the same service queue.

## What the company data shows

TaskUs recorded the highest compound annual revenue growth in the sample at 19.88%. Genpact had the highest FY2025 operating margin at 14.77%. The 13 AI activities linked to the financial panel lack confirmed implementation years. The data cannot establish how much AI contributed to either result.

The [company comparison](04_Analysis/SQL/results/company_trends.csv) covers Teleperformance, Concentrix, Genpact, TTEC and TaskUs. Each group retains its reporting currency. The model above uses separate, hypothetical Indonesian prices and volumes.

## Explore the project

| Area | Files |
|---|---|
| Research design | [Questions and hypotheses](01_Research_Design/Research_Brief.md) · [Evidence matrix](03_Data/Evidence_Matrix/BPO_Research_Evidence_Matrix.xlsx) · [Source register](03_Data/Clean/sources.csv) |
| Data | [Dictionary and CSV files](03_Data/Clean/README.md) · [Coverage gaps](03_Data/Data_Gap_Report_Day_7.md) · [Financial sources](03_Data/Clean/financial_panel.csv) |
| Analysis | [SQL queries](04_Analysis/SQL/day9.sql) · [SQL results](04_Analysis/SQL/README.md) · [Python notebook](04_Analysis/Python/BPO_EDA.ipynb) |
| Visualization | [Dashboard and Power BI guide](06_Visualization/README.md) · [Open the dashboard](https://bpo-ai-research.vercel.app/dashboard) |
| Publication | [Report in Markdown](07_Final_Report/Research_Report.md) · [Release checks](QA.md) |

This study uses public secondary sources and selected disclosures through 2026. No practitioner interviews were conducted. The source checks verify attribution and internal consistency. They cannot validate suppliers’ underlying operational records.

## Reproduce locally

From the repository root, use Python 3.10+ and Node.js 24. Run these commands in order. An interactive notebook session uses IPython for SVG display.

```shell
python 04_Analysis/Python/clean_day8.py
python 04_Analysis/SQL/run_day9.py
python 04_Analysis/Python/eda.py
python 06_Visualization/dashboard.py
python 06_Visualization/Power_BI/build.py
python verify_release.py
python build_site.py
```

The scripts replace generated data, notebook and dashboard files. Review the Excel assumptions, slides and report separately after changing inputs. Open `index.html` locally to explore the portfolio. The static site build stages eighteen public files in `dist/bpo-ai-research` for Vercel.

**Ibrahim** · Information Systems student, Universitas Pembangunan Nasional “Veteran” Yogyakarta

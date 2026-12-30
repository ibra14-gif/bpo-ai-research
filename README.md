# Who captures the value of AI in outsourcing?

**Ibrahim · Independent Research**  
Contact center economics in Indonesia and five global providers, FY2020–25

[Eight-page analysis](09_LinkedIn_Content/Ready_EN/Who_captures_the_value_of_AI_v2.pdf) · [LinkedIn caption](09_LinkedIn_Content/Ready_EN/Caption.txt) · [Contract simulator](06_Visualization/Dashboard.html)

![Glass headset refracting two beams of light](07_Final_Report/headset.png)

## The contract question

In a hypothetical contact center, automating 20% of cases saves the client IDR 200 million a month. After technology costs, the provider saves IDR 60 million. Monthly contribution falls from IDR 150 million to IDR 10 million. How would a fee per accepted case change that result?

The study compares three billing methods at the same workload. A separate review of five providers’ financial results puts the scenario in context.

## Results and downloads

[Portfolio](index.html) · [One-page brief](07_Final_Report/Executive_Summary.pdf) · [Full report](07_Final_Report/Research_Report.pdf) · [Markdown edition](07_Final_Report/Research_Report.md) · [Executive slides](08_Presentation/Executive_Deck.pptx)

TaskUs led compound revenue growth at 19.88% over FY2020–25. Genpact recorded the highest FY2025 operating margin at 14.77%. The study cannot assign those differences to AI. None of the twelve activities linked to the group panel includes a confirmed implementation year.

The [Excel simulation](04_Analysis/Excel/Contract_Model.xlsx) compares three pricing structures. At 20% automation and 95% acceptance, the illustrative provider needs IDR 9,895 per accepted case to preserve its original contribution. Try other assumptions in the [interactive dashboard](06_Visualization/Dashboard.html). Download the HTML file to run it locally.

The study uses secondary sources. The [interview guide](05_Primary_Research/Interview_Guide/Guide.md) supports future validation. No interview results are included. See [release checks and limitations](QA.md).

## Research files

The [research brief](01_Research_Design/Research_Brief.md) defines the questions, hypotheses and study design. The [Muse.ai source list](02_Secondary_Research/Muse_Research/sources.md) records the three initial reports. The workbook tracks individual claims and their verification status. Several claims may come from the same study.

The [financial dataset](03_Data/Processed/company_financial_performance.csv) covers five global providers across FY2020–2025. See the [collection notes](02_Secondary_Research/Financial_Data_Day_4.md) for currency units, workforce definitions and limits on comparisons with Indonesian operations.

The [AI adoption register](03_Data/Processed/ai_adoption_implementation.csv) distinguishes pilots, product launches and operational use. The [linked panel](03_Data/Processed/ai_financial_panel.csv) keeps one row per provider and fiscal year. See the [Day 5 notes](02_Secondary_Research/AI_Adoption_Day_5.md) for coverage and measurement limits. A year without a recorded event does not establish that a provider used no AI.

## Day 6 findings

The [client satisfaction dataset](03_Data/Processed/client_satisfaction.csv) separates buyer feedback, end-user scores and service-level diagnostics. The [case register](03_Data/Processed/ai_replacement_cases.csv) and [workforce indicators](03_Data/Processed/workforce_outcomes.csv) distinguish staffing decisions from vendor replacement. The [Day 6 report](02_Secondary_Research/Client_Satisfaction_Day_6.md) documents coverage and interpretation limits.

## Day 7 data quality

The [data gap report](03_Data/Data_Gap_Report_Day_7.md) documents the checks, limitations and evidence needed for each hypothesis. All 30 company-year records reconcile across the financial files. None of the 12 AI records linked to the panel has a recorded implementation year, so the panel currently supports descriptive comparisons only.

Run the [local audit](04_Analysis/Python/audit_day7.py) with `python 04_Analysis/Python/audit_day7.py` using Python 3.10 or later.

## Day 8 clean dataset

Start with the [financial panel](03_Data/Clean/financial_panel.csv) for company-year analysis. The [data dictionary](03_Data/Clean/README.md) covers all seven CSVs, missing values, currency units and join checks. Run `python 04_Analysis/Python/clean_day8.py` to rebuild them from the existing inputs.

## Day 9 SQL analysis

The [SQL findings](04_Analysis/SQL/README.md) compare five providers across FY2020–2025 and document the limits of AI reporting. The [SQLite views](04_Analysis/SQL/day9.sql) generate the [company comparison](04_Analysis/SQL/results/company_trends.csv) and six supporting tables.

## Research Objectives

- Analyze the development of the BPO industry.
- Evaluate client satisfaction and outsourcing effectiveness.
- Investigate AI adoption across business processes.
- Analyze financial performance and workforce productivity.
- Assess the sustainability of FTE-based pricing models.
- Identify alternative business models.
- Develop evidence-based strategic recommendations.

## Main Research Question

How can BPO companies maintain profitability, relevance,
and competitive advantage as artificial intelligence
enables clients to automate previously outsourced processes?

## Research Scope

| Category | Description |
|---|---|
| Industry | Business Process Outsourcing |
| Geographic Scope | Global, with a focus on Indonesia |
| Financial Analysis Period | 2020–2025 |
| Additional Industry Evidence | 2026 |
| Research Type | Independent Business Research |
| Methodology | Quantitative and Qualitative Analysis |

## Industry Focus

- Contact Center
- Customer Service
- Telemarketing
- Telesales
- Collection

## Research workflow

1. Secondary Research
2. Source Verification
3. Data Collection and Cleaning
4. Exploratory Data Analysis
5. Financial Performance Analysis
6. Business Model Analysis
7. Scenario and Sensitivity Analysis
8. Practitioner interview design for future fieldwork
9. Strategic Recommendations

## Tools

| Tool | Purpose |
|---|---|
| Microsoft Excel | Data collection and financial modeling |
| SQL | Data querying and analysis |
| Python | Data cleaning and exploratory analysis |
| Power BI | Interactive data visualization |
| GitHub | Version control and documentation |

## Project Deliverables

- [x] [Research Proposal](01_Research_Design/Research_Brief.md)
- [x] [Research Evidence Matrix](03_Data/Evidence_Matrix/BPO_Research_Evidence_Matrix.xlsx)
- [x] [Data Quality Assessment](03_Data/Data_Gap_Report_Day_7.md)
- [x] [Clean Dataset](03_Data/Clean/README.md)
- [x] [Internal data checks](04_Analysis/Python/audit_day7.py)
- [x] [SQL Analysis](04_Analysis/SQL/README.md)
- [x] [Python analysis](04_Analysis/Python/BPO_EDA.ipynb)
- [x] [Financial simulation](04_Analysis/Excel/Contract_Model.xlsx)
- [x] [Power BI project and browser dashboard](06_Visualization/README.md)
- [x] [Strategic analysis](04_Analysis/Business_Analysis.md)
- [x] [Research report](07_Final_Report/Research_Report.pdf)
- [x] [Executive presentation](08_Presentation/Executive_Deck.pptx)
- [x] [Five LinkedIn drafts](09_LinkedIn_Content/Posts.md)
- [x] Indonesian LinkedIn post with [caption](09_LinkedIn_Content/Siap_Posting/Caption.txt) and [seven-page carousel](09_LinkedIn_Content/Siap_Posting/AI_dan_Biaya_Contact_Center.pdf)

## Reproduce locally

Run from the project root with Python 3.10+ and Node.js 24. The notebook generator executes the analysis using the standard library. Interactive reruns use IPython for SVG display.

```shell
python 04_Analysis/Python/clean_day8.py
python 04_Analysis/SQL/run_day9.py
python 04_Analysis/Python/eda.py
python 06_Visualization/dashboard.py
python 06_Visualization/Power_BI/build.py
python verify_release.py
```

These commands replace generated data, notebook and dashboard files. The report, workbook and slides reflect the December 2026 snapshot and require editorial review after a data change.

## Research Integrity

AI-assisted tools are used for preliminary research,
literature discovery, and research organization.

The evidence matrix records source checks. Internal reconciliation does not independently validate providers’ operational claims.

Historical data, market estimates, forecasts, and
hypothetical simulations are labeled separately.

The report discloses limitations and potential selection bias.

## Author

**Ibrahim**

Information Systems Student
Universitas Pembangunan Nasional "Veteran" Yogyakarta

Interested in Business Consulting, Data Analytics,
Business Intelligence, and Digital Transformation.

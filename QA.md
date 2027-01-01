# Release review · 29 December 2026

## Scope

The secondary study covers five global groups and selected Indonesian disclosures. No practitioner supplied primary data.

| Deliverable | Review performed | Remaining boundary |
|---|---|---|
| [SQL](04_Analysis/SQL/README.md) and [notebook](04_Analysis/Python/BPO_EDA.ipynb) | Rebuilt 30 group-years, 25 growth rates, 28 worker ratios and 22 annual changes. Checked three SVG charts. | Python executed the cells directly. Interactive Jupyter was not required. |
| [Model](04_Analysis/Excel/Contract_Model.xlsx) | Tested 95%, 85% and zero acceptance, a missing capacity input and a restored baseline in HyperFormula. Reconciled 12 contributions to independent arithmetic. | ExcelJS export and cached formulas. Native Excel recalculation remains untested. |
| [Dashboard](06_Visualization/README.md) | Browser checks covered the 2020 growth gap, three Indonesian activities and 85% acceptance. Power BI field references and 17 definition files checked separately. | Power BI Desktop was unavailable. Verify rendering and refresh in Desktop before distributing the PBIP as a tested product. |
| [Report](07_Final_Report/Research_Report.pdf) and [brief](07_Final_Report/Executive_Summary.pdf) | Reviewed the rendered 17-page report and extracted the executive page as a one-page brief. | Verification records document the sources used. No independent audit of corporate claims or full live URL recheck. |
| [Slides](08_Presentation/Executive_Deck.pptx) | Reviewed a browser layout preview, 11 slides, source notes and package XML. | Local PowerPoint rendering remains untested. |
| [Portfolio](https://bpo-ai-research.vercel.app/) and [post drafts](09_LinkedIn_Content/Posts.md) | The static Vercel deployment uses only files selected by the site builder. | GitHub pushes do not trigger deployments. The post index tracks LinkedIn publication separately. |

## Reproduction and sharing

To update the existing Vercel project, run `python build_site.py` and review `dist/bpo-ai-research`. From the root, run `vercel deploy --cwd dist/bpo-ai-research --prod` with the Vercel CLI linked to the correct account and project. Use the generated directory as the deployment source. Keep working files and private notes outside it.

The English [LinkedIn carousel](09_LinkedIn_Content/Post_01_AI_Savings/Ready_EN/Who_captures_the_value_of_AI.pdf) and [caption](09_LinkedIn_Content/Post_01_AI_Savings/Ready_EN/Caption.txt) use the illustrative workbook. The 93.3% change measures monthly contract contribution in one scenario. The HTML dashboard reproduces the Pilot and Rework values at 95% and 85% acceptance. The eight PDF pages were reviewed at phone width. The [Indonesian carousel](09_LinkedIn_Content/Post_01_AI_Savings/Ready_ID/Siapa_yang_Menikmati_Penghematan_AI.pdf) and [caption](09_LinkedIn_Content/Post_01_AI_Savings/Ready_ID/Caption.txt) use the same scenarios and figures.

Run the commands in [README](README.md) in sequence. The release check tests this specific snapshot. Review the expected figures when extending the period. Files in the interview results folder, source report PDFs and the three imported research texts stay local by default. Research notes link to the original publishers. The final report names the original publishers and links to the public sources.

Review the model assumptions before using them for a real contract. No company supplied the illustrative prices, service volumes or technology costs. The [interview protocol](05_Primary_Research/Interview_Guide/Guide.md) covers consent and evidence collection for a future update.

## AI adoption update

[TaskUs announced its consulting practice](https://ir.taskus.com/news-releases/news-release-details/taskus-launches-agentic-ai-consulting-practice-lead-businesses/) on February 27, 2025. AI018 (S52) records a launch with no verified internal start date. The curated register now has 18 activities. Thirteen match nine of 30 company-years. The other 21 company-years have no matching activity in this sample. Financial totals and the 25 outcome metrics are unchanged.

The [English](09_LinkedIn_Content/Post_03_AI_Adoption/Ready_EN/What_Counts_as_AI_Adoption.pdf) and [Indonesian](09_LinkedIn_Content/Post_03_AI_Adoption/Ready_ID/Kapan_AI_Disebut_Sudah_Digunakan.pdf) carousels each contain six pages. The final comparison uses hypothetical service times and repeat contacts.

## Revenue per employee sensitivity

The [SQL view](04_Analysis/SQL/results/headcount_sensitivity.csv) and Python notebook independently reproduce TaskUs growth of 7.1469% using December headcount and 2.4223% with two-point estimates. Their unrounded difference is about 4.7246 percentage points. The second method needs three consecutive closing counts for annual growth. The dashboard defaults to TaskUs FY2025 under [Headcount](https://bpo-ai-research.vercel.app/dashboard#headcount). Both post 2 carousels use six pages.

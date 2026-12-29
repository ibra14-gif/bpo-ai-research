# The future of BPO in the age of AI

What happens to a contact center contract when automation reduces billable work?

Ibrahim

Independent research on Indonesia and five global providers

29 December 2026

---

## Executive summary

# Test a new fee on one service queue

An Indonesian contact center should first calculate what a customer would pay for a resolved case while continuing to invoice under the current contract. This gives the buyer and provider a way to test the economics before either side accepts a new pricing rule.

### Why this matters

At a fixed fee per full-time equivalent (FTE), the provider can lose revenue faster than it saves on payroll. In our illustrative month, automation removes 20 of 100 billable FTEs. Revenue falls by IDR 200 million. Payroll falls by IDR 140 million, but the technology adds IDR 80 million. Monthly contribution falls from IDR 150 million to IDR 10 million.

| Contract at 20% automation | Revenue | Cost | Contribution |
|---|---:|---:|---:|
| FTE | 800 | 790 | 10 |
| Per accepted case | 902.5 | 790 | 112.5 |
| Retainer plus case fee | 875 | 790 | 85 |

All figures above are hypothetical IDR millions per month at 95% acceptance. Even the best of these three quotes falls short of the original IDR 150 million contribution.

### What the evidence supports

Across five global groups, TaskUs led revenue growth while Genpact earned the highest FY2025 operating margin. No event linked to the five-group panel has a known implementation year. None of nine selected cases confirms that AI displaced an entire outsourcing contract. These observations leave the size of the AI effect unresolved.

### The decision after 90 days

Test a routine status inquiry alongside a comparable queue. Reconcile repeat contacts before counting a case as resolved. Change the fee only if the buyer sees lower cost per valid resolution, service quality holds and the provider meets its contribution target. Keep a named human owner for exceptions.

> Evidence base · FY2020–25 group accounts, selected disclosures through 2026 and a hypothetical monthly contract. No practitioner interviews were available.

---

## 01 / Research design

# From a customer request to a provider’s margin

A customer asks where an order is. A bot returns the latest status. The request looks complete in the contact log. If the customer calls again because the parcel never arrived, the first interaction may have shifted work to another channel. Which event earns a fee?

That distinction connects the research questions. Client value depends on whether the underlying issue closes. Vendor revenue depends on what the contract counts. Profitability depends on the cost of all attempts, including the failed ones.

| Evidence | Observation unit | Question it can address |
|---|---|---|
| Five providers | 30 group-years | How did reported results change? |
| AI register | 17 activities, 25 metrics | What did each company report? |
| Client register | 16 indicators, 15 values | Whose experience did it measure? |
| Case review | Nine selected cases | Did the previous supplier lose scope? |
| Simulation | One hypothetical month | Who bears the cost of rework? |

### Analytical boundaries

The study covers customer contact, including sales and collections, with the most detailed evidence in service operations. The five global providers form a purposive comparison group. Their consolidated results combine different service lines, currencies and acquisition histories. They cannot establish the financial results of Indonesian subsidiaries.

The analysis keeps a single record for each group and fiscal year. Joining individual AI activities directly would produce 34 rows and repeat revenue for four group-years. The SQL model counts events before joining. Missing observations stay blank.

> Method · Research brief RQ1–RQ8, Day 7 data gap report, Day 8 data dictionary and Day 9 annual performance view. The study uses secondary evidence throughout.

---

## 02 / Indonesia

# A growing market can still change what it buys

A buyer can spend more on outsourced services while buying fewer hours of routine work. For example, a provider might handle more complex exceptions or maintain the systems that route cases. A broad estimate of market spending cannot establish the direction of demand for agents.

| Indonesian BPO services | USD billion | Evidence type |
|---|---:|---|
| 2025 | 2.13 | Market estimate |
| 2026 | 2.34 | Market estimate |
| 2031 | 3.78 | Publisher forecast |

Mordor Intelligence estimates a 10.03% compound annual growth rate for 2026–31. This is a commercial forecast for a broad mix of BPO services. It excludes any assurance that an individual contact center will grow at that rate. The rounded endpoints need not reproduce the publisher’s precise rate.

### Why use one series?

Two other publications put the 2025 market at USD 2.6 billion and USD 3.0 billion. Their treatment of related services and underlying inputs differs. Averaging the three would conceal those choices. This report uses a single internally consistent series for context and excludes market growth from the contract simulation.

### What a local operator should measure

Start with a monthly bridge from incoming requests to unique issues, accepted resolutions and billed units. Separate organic volume changes from changes in the processes a buyer delegates. The distinction reveals whether a supplier is losing work, handling it faster or moving into a different service.

> Sources · Mordor Intelligence, Indonesia BPO Services, S01. Evidence matrix E001, E006 and E011–E018. Alternative estimates appear in the source verification report.

---

## 03 / Financial performance

# Sales growth and margins tell different stories

TaskUs expanded from USD 478.0 million of revenue in FY2020 to USD 1,183.5 million in FY2025. Genpact grew more slowly but earned the highest operating margin of the five groups in the last year. These comparisons answer different questions for a buyer assessing whether a supplier can support a long transition.

| Group | Revenue CAGR | FY2025 growth | FY2025 margin |
|---|---:|---:|---:|
| TaskUs | 19.88% | 18.95% | 11.88% |
| Concentrix | 15.80% | 2.15% | −9.34% |
| Teleperformance | 12.24% | −0.69% | 10.33% |
| Genpact | 6.49% | 6.56% | 14.77% |
| TTEC | 1.86% | −3.20% | −5.48% |

### Reading the comparison

The compound rate uses five intervals between the six annual observations. Operating margin divides reported operating income by revenue. Growth uses each company’s own reporting currency. Teleperformance reports in euros, the other four in US dollars. Concentrix closes in November, one month earlier than the others.

Acquisitions changed the businesses being compared. Teleperformance consolidated Majorel in 2023 and ZP Better Together in 2025. Concentrix combined with Webhelp in 2023, making 2024 the first full year of the combined operation. The table captures reported growth, including these changes.

### A question for procurement

Ask a supplier to reconcile the proposed service line with its group figures. A profitable group can still offer an uneconomic contract if integration costs sit outside the quote.

> Sources · FY2020–25 annual reports listed in the financial panel. Company trends view, calculated from original currency amounts. See the source guide on the final page.

---

## 04 / Operating risk

# Two large charges complicate the margin comparison

Concentrix grew sales in FY2025 while reporting an operating loss. TTEC reported both a sales decline and an operating loss. The size of the impairment charges warrants a separate review before assigning either outcome to a change in service delivery.

| FY2025, USD millions | Concentrix | TTEC |
|---|---:|---:|
| Revenue | 9,825.771 | 2,136.899 |
| Reported operating income | −918.183 | −117.145 |
| Impairment expense included | 1,527.726 | 207.367 |
| Arithmetic sum of the last two rows | 609.543 | 90.222 |

The final row isolates the size of one expense. It leaves all other accounting items unchanged. It is neither a management earnings measure nor a forecast of what either firm would earn next year. Reported margins elsewhere in this study retain the charges.

### How stable is the relationship?

For 25 annual comparisons, the Pearson correlation between revenue growth and the change in operating margin is −0.106. Excluding years flagged for acquisitions or impairment gives −0.402 across 18 comparisons. Excluding only TaskUs from the full sample gives +0.316 across 20 comparisons.

TaskUs recorded a 17.66 percentage point margin decline in 2021 followed by a 15.87 point recovery in 2022. Its influence on the pooled comparison makes the direction of the correlation sensitive to sample choice. Repeated observations also share company characteristics. We use the correlations to identify years for review and draw no inference about AI.

> Sources · Concentrix and TTEC FY2025 filings, S20 and S22. The Python notebook ranks annual margin changes and repeats the calculation after excluding each firm.

---

## 05 / Productivity

# Revenue per worker depends on the denominator

At TaskUs, revenue per employee recovered by 7.15% in FY2025 but remained 10.80% below its FY2020 value. Both statements are true. The first measures one year of recovery. The second spans the company’s expansion from roughly 23,600 to 65,500 workers.

| Group | FY2020 per worker | FY2025 per worker | Change |
|---|---:|---:|---:|
| Teleperformance | EUR 14,957 | EUR 21,023 | +40.56% |
| Concentrix | USD 17,480 | USD 21,595 | +23.54% |
| Genpact | USD 38,439 | Unavailable | Unavailable |
| TTEC | USD 31,955 | USD 41,900 | +31.12% |
| TaskUs | USD 20,256 | USD 18,069 | −10.80% |

### Where the ratio breaks down

The numerator covers a full year. The denominator captures headcount at year end. A late acquisition can add employees to the closing count while contributing only a few months of sales. A shift into higher priced services can raise the ratio with no improvement in handling time.

Of 30 observations, nine have reported counts without an approximation marker and 19 use approximate counts. Genpact disclosed more than 146,500 workers in 2025 and TTEC more than 60,000 in 2023. Both ratios remain missing. This leaves 28 levels and 22 consecutive changes.

### A better test for the pilot

Count paid hours across initial handling, escalation and repeat contacts per 1,000 accepted resolutions. Compare cases of similar complexity on the same channel. Track quality separately so that faster closures cannot disguise a larger backlog.

> Sources · Workforce disclosures in the financial panel and annual performance view. Counts refer to group employees. Billing FTEs belong to the contract model.

---

## 06 / Technology

# Product sales reveal little about internal adoption

TaskUs disclosed USD 214.218 million of AI Services revenue in FY2025. The category includes work supporting clients’ AI systems. A provider can grow that line by adding people to data operations, even while another team automates customer support.

| TaskUs | AI Services, USD M | Share of sales | Activities recorded |
|---|---:|---:|---:|
| FY2023 | 131.680 | 14.25% | 1 |
| FY2024 | 135.107 | 13.58% | 2 |
| FY2025 | 214.218 | 18.10% | 0 |

### A missing event is a reporting gap

The register contains 17 activities. Twelve link to eight group-years, four concern organizations outside the group sample and one falls after FY2025. The remaining 22 group-years have no matching activity record. Even TaskUs has no FY2025 match despite reporting its largest AI Services sales figure in this series.

None of the twelve linked records identifies the year implementation began. Assigning the press release year as a start date could reverse the apparent sequence of investment and performance. The evidence cannot support a comparison between adopters and non-adopters.

### How to close the gap

Ask for the date a tool first handled live traffic, the share of eligible cases it actually touched and a log of changes to routing rules. Keep purchases, pilots and customer deployments separate. A contract to buy cloud capacity provides no direct measure of agent usage.

> Sources · TaskUs FY2025 annual filing, revenue note, page 75. Activity register AI001–AI017. The financial panel separates AI Services revenue from cost savings.

---

## 07 / Client experience

# Meeting service targets can leave problems open

In the 2026 ISG survey, 52% of 250 decision makers agreed that providers met service levels while operational problems persisted. A service level agreement may reward answering a call quickly even if another team must resolve the issue later.

| Observation | Result | Interpretation |
|---|---|---|
| ISG survey | 52% | Operational issues despite SLA attainment |
| Deloitte managed or operate | 88% | Met or exceeded expectations |
| Deloitte comparison group | 71% | Same question without that model |
| Energy client pilot | 72% to 81.8% | End-user satisfaction in one case |

### Keep the respondents visible

The 17 percentage point difference in Deloitte’s survey describes two buyer groups. The source does not give the group sizes in the cited exhibit. Buyers may have selected their service models for different reasons. The gap cannot establish the benefit a new customer would receive.

Concentrix reported a 9.8 percentage point increase in customer satisfaction in an energy client pilot. The same pair appears in the AI outcome and satisfaction registers. Matching the source and metric identifiers counts it once. There is no comparable cost series for those users.

### What belongs on the invoice?

Require the buyer and vendor to reconcile the original reason for contact to the final disposition. A reopened case within an agreed window reverses provisional credit. Keep buyer reviews and end-user satisfaction visible alongside the count of accepted resolutions.

> Sources · ISG, The Global State of BPO Report 2026, R16. Deloitte Global Outsourcing Survey 2024, page 14, R01–R02. Concentrix iX Hero, S26, R13–R14.

---

## 08 / Contract displacement

# Staff changes alone cannot establish vendor loss

A buyer can reduce paid hours, move work back in house or cancel an entire service. These decisions create different risks for a provider. Evidence of one does not establish the others.

| Selected evidence | What happened | What remains unknown |
|---|---|---|
| Commonwealth Bank | Reversed a plan affecting 45 roles | Net change in outsourced volume |
| MoneyLion | Agents used TaskUs assistance | Change in billable seats |
| Energy client | Concentrix piloted agent support | Long-run cost per resolution |
| Infomedia | Reported partial automation | Change in contract value |
| TSB | Technology migration comparison | No AI attribution intended |

Of nine cases, only three identify a prior provider. None establishes the prior supplier, termination scope, effective date and full transfer of that work to AI together. This deliberately varied sample includes failed pilots and a comparison without AI. It cannot estimate a replacement rate.

### Workforce evidence has a different denominator

Gartner reported that 21% of 275 service and support leaders had reduced agent headcount because of AI. The 16.7% average reduction concerns organizations that cut staff. It cannot be applied to all 275 respondents. The same research separates reported rehiring from plans to rehire. Adding the two would mix actions and intentions.

### A contract test

Ask the buyer for monthly volume assigned to each provider before and after the change, including work transferred to internal teams. Confirm the dates against invoices or amendments. A fall in outsourced share with stable total demand would justify investigating partial displacement.

> Sources · Case register C01–C09, ABC News S43, TaskUs S32 and Gartner S42, workforce indicators W01–W05. The bank’s reversal does not establish 45 new hires.

---

## 09 / Local application

# Start with Indonesian service records

Infomedia provides the clearest local operating claim in the register. Telkom reports traffic growth of up to 30% with unchanged staffing and agent productivity gains of up to 20% under a combined automation, analytics and AI initiative. These are upper limits from the provider. The disclosure does not isolate an AI effect.

| Local activity | Evidence available | Next record to request |
|---|---|---|
| Infomedia, 2024 | Client operations | Baseline period and paid hours |
| TP Indonesia, 2025 | Product launch | Live traffic by queue |
| Transcosmos Indonesia, 2026 | Product launch | First production date and errors |

The available Infomedia customer experience disclosure names satisfaction and loyalty measures without reporting their values. No Indonesian satisfaction average follows from that disclosure. Separate and comparable local income statements for all five Indonesian candidates were also unavailable.

### Which process should go first?

For customer service, start with a logged request such as an order status check. In telemarketing and telesales, a completed call can have little value if the customer cancels the order. Evaluate retained sales after the cancellation window and track complaints.

For collections, the buyer should retain control over disputed balances and vulnerable-customer escalations. Start with administrative support under human review. Defer any fee linked to collections until the buyer can audit conduct and compare account difficulty. These are proposed operating controls.

> Sources · Telkom Indonesia S17 and S47, TP Indonesia S33 and Transcosmos S34. Local disclosures appear in AI014–AI016. The process recommendations require testing.

---

## 10 / Illustrative economics

# A smaller invoice can erase payroll savings

Consider 100,000 cases per month. One full-time equivalent handles 1,000 manual cases. A supplier charges IDR 10 million per FTE, pays IDR 7 million in loaded payroll and carries IDR 150 million in monthly operating costs. The starting contribution is IDR 150 million.

| IDR millions per month | Manual | 20% automated | Change |
|---|---:|---:|---:|
| Billable FTEs (count) | 100 | 80 | −20 |
| FTE revenue | 1,000 | 800 | −200 |
| Payroll | 700 | 560 | −140 |
| Fixed operations | 150 | 150 | 0 |
| AI platform and usage | 0 | 80 | +80 |
| Contribution | 150 | 10 | −140 |

The platform costs IDR 40 million whenever active. Processing 20,000 automated cases at IDR 2,000 each adds another IDR 40 million. The total delivery cost drops from IDR 850 million to IDR 790 million. The buyer captures a larger reduction in the invoice than the supplier saves.

### Who can actually release capacity?

The calculation assumes paid capacity falls immediately with billable demand. If all 100 employees remain on payroll during transition, cost rises to IDR 930 million and FTE contribution becomes negative IDR 130 million. Before signing a price change, identify where released hours will go and when payroll costs can change.

> Model · Contract Model, Assumptions C6:F17 and Build C19:F34. Hypothetical IDR amounts exclude taxes and implementation costs. Contract contribution differs from group operating income.

---

## 11 / Pricing options

# Rejected cases change which offer earns more

The supplier offers two alternatives. One pays IDR 9,500 per accepted case. The other pays a monthly IDR 400 million retainer plus IDR 5,000 per accepted case. A rejected case earns no variable fee. Each comparison holds total volume at 100,000 cases.

| Contribution, IDR M | Manual | Pilot | Rework | Scale |
|---|---:|---:|---:|---:|
| Automation | 0% | 20% | 20% | 40% |
| Acceptance | 100% | 95% | 85% | 95% |
| FTE billing | 150 | 10 | 10 | −90 |
| Per accepted case | 100 | 112.5 | 17.5 | 212.5 |
| Retainer plus fee | 50 | 85 | 35 | 185 |

### Where the two alternatives cross

The outcome price earns IDR 4,500 more per accepted case. It overtakes the retainer at 88,889 accepted cases, the first whole case above 400 million divided by 4,500. At 85% acceptance the retainer earns IDR 17.5 million more. At 95% the outcome offer earns IDR 27.5 million more.

### A price floor for negotiation

At the pilot cost of IDR 790 million and 95,000 accepted cases, the supplier needs at least IDR 8,316 per case to cover costs in whole rupiah. To preserve the original IDR 150 million contribution, the floor rises to IDR 9,895. The proposed IDR 9,500 covers delivery but falls short of that target. Extra rework would raise both floors.

> Model · Summary C6:F19. Each column uses the same cost for all three offers. Only the acceptance rate changes between Pilot and Rework. The scenarios are illustrations, without estimated probabilities.

---

## 12 / Commercial strategy

# Match the fee to the work the provider controls

An outcome fee makes sense when both parties can verify closure and the provider can influence it. A provider cannot fix a delayed shipment on its own. Charging only for final delivery would make its revenue depend on the carrier. The contract can instead pay for a verified investigation and timely escalation.

| Service condition | Candidate fee | Main safeguard |
|---|---|---|
| Unpredictable escalations | Reserved FTE capacity | Agreed availability and review date |
| Repeatable, traceable requests | Per accepted resolution | Reopen window and duplicate checks |
| Mixed or volatile queues | Retainer plus variable fee | Minimum capacity and audit rights |
| Process outside vendor control | Limited assisted pilot | Human owner and stop rule |

### What changes for a provider?

A client can compare a supplier’s quote with the cost of running a tool internally. In that negotiation, the supplier should show which errors it catches, what it does when an integration fails and who restores service. Evidence of exception handling is more useful than a count of product launches.

The provider also depends on software suppliers. If a model price rises, the variable cost of accepted cases changes. Ask for usage logs and agree when either party can reopen pricing. Keep a manual fallback until switching and recovery have been tested.

### Priorities

First reconcile case identifiers and reopen rules. Next run the parallel invoice. Defer a broad pricing conversion until after a complete billing cycle and quality review. This sequence lets the account team learn about disputed outcomes before taking on commercial risk.

> Interpretation · The strategy compares buyer power, substitution and technology dependency with the modeled fee incentives. No interview evidence establishes a buyer’s willingness to pay.

---

## 13 / Decision plan

# Run two invoices against the same cases

The proposed 90-day pilot keeps the existing invoice in force. The second invoice is a calculation for discussion. Neither party transfers billing risk until the evidence is reconciled.

| Window | Owner | Deliverable |
|---|---|---|
| Days 1–30 | Buyer operations | Queue definition and baseline |
| Days 31–60 | Provider operations | Assisted queue and comparison logs |
| Days 61–90 | Finance and quality leads | Reconciled invoices and decision |

### Define a valid resolution

Use a unique issue identifier across channels. Credit one resolution after seven days without reopening for the same issue. Agree how to treat unrelated follow-ups. Give the final week of cases time to mature before review. Match the comparison queue on issue type, language, channel and time of day. Record any changes in routing.

### A proposed decision rule

Advance only if buyer cost per accepted case falls and provider contribution meets the agreed floor after technology and transition costs. Require satisfaction to hold within an agreed tolerance, no rise in repeat contacts and no unresolved critical handling errors. Set the tolerance and minimum sample before launch. If a serious error occurs, return affected cases to human review.

If the financial tests disagree, renegotiate the fee or minimum volume. If quality is uncertain, extend measurement. If repeat handling consumes the savings, stop expansion. The account lead should document both the decision and the evidence that would reverse it.

> Pilot design · The seven-day window and 90-day schedule are proposals. The sponsor must agree to the service definitions before live testing.

---

## 14 / Conclusions

# What would change the recommendation?

The strongest result is arithmetic. With a fixed rate per FTE and no minimum commitment, losing billable capacity reduces revenue. Whether that hurts profit depends on how quickly costs fall and what a buyer will pay for a verified outcome.

| Hypothesis | Current judgment | Evidence needed next |
|---|---|---|
| H1 · Productivity | Case signals only | Matched hours per resolution |
| H2 · Routine labor | Some reported reductions | Paid hours by task and volume |
| H3 · FTE exposure | Conditional in model | Contract minimum and actual rates |
| H4 · Vendor reliance | Full displacement unresolved | Scope amendments and invoices |
| H5 · Hybrid service | Cost and quality unpaired | Comparable queues with both |
| H6 · Outcome pricing | Depends on acceptance | Disputes and realized fees |
| H7 · Governance | Plausible buyer value | Renewal decisions and interviews |

### What remains open

The study cannot determine the share of the Indonesian market affected by substitution. Neither an industry forecast nor a small set of vendor announcements supplies the denominator. Cases may overrepresent results that companies want to publicize. The seven hypotheses remain open to empirical testing.

The next useful evidence is one matched set of invoices, operating logs and quality reviews. If a buyer already pays a guaranteed minimum, automation may leave revenue intact for a period. If paid labor cannot adjust, savings may arrive much later than the first automated interaction. Either finding would change the negotiating position.

> Scope · FY2020–25 financial results, 2026 contextual evidence and one illustrative model. A case showing no confirmed replacement cannot establish that replacement never occurs.

---

## 15 / Source guide

# How to trace the evidence

The financial panel identifies the source and page for each amount and a separate workforce source where applicable. The links below point to the latest statements used for the company comparison. Prior years remain in the panel.

| Company | FY2025 financial statement | Focus |
|---|---|---|
| Teleperformance | [Consolidated accounts](https://www.tp.com/media/p54drfbe/2025-annual-results-consolidated-financial-statements.pdf) | Revenue and consolidation |
| Concentrix | [Annual filing](https://www.sec.gov/Archives/edgar/data/1803599/000180359926000027/cnxc-20251130.htm) | Operating result and impairment |
| Genpact | [Annual filing](https://www.sec.gov/Archives/edgar/data/1398659/000139865926000004/g-20251231.htm) | Margin and workforce |
| TTEC | [Annual filing](https://www.sec.gov/Archives/edgar/data/1013880/000110465926020532/ttec-20251231x10k.htm) | Impairment and revenue |
| TaskUs | [Annual filing](https://www.sec.gov/Archives/edgar/data/1829864/000182986426000012/task-20251231.htm) | AI Services, page 75 |

### Market and customer evidence

[Mordor Intelligence](https://www.mordorintelligence.com/industry-reports/indonesia-business-process-outsourcing-services-market) provides the Indonesia series. [ISG](https://isg-one.com/docs/default-source/default-document-library/state-of-bpo-report-2026.pdf) and [Deloitte](https://www.deloitte.com/content/dam/assets-shared/docs/services/consulting/2025/global-outsourcing-survey-2024.pdf) describe buyer experience. [Concentrix](https://www.concentrix.com/about/news/concentrix-launches-ix-hero-agentic-ai-apps/) reports the agent pilot. [Telkom Indonesia](https://www.telkom.co.id/sites/berita/id_ID/news/catat-pertumbuhan-laba-bersih-30%2C-infomedia-kembangkan-teknologi-3a-untuk-pertumbuhan-berkelanjutan-2391) reports the local results. [Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-11-05-gartner-survey-finds-21-percent-of-service-and-support-leaders-have-reduced-human-agent-headcount-because-of-ai) reports staffing decisions. [ABC News](https://www.abc.net.au/news/2025-08-21/cba-backtracks-on-ai-job-cuts-as-chatbot-lifts-call-volumes/105679492) documents the bank reversal.

### Reproduction and disclosure

The evidence matrix contains 80 claims with 27 directly cited source IDs. Multiple claims can share a study. The local checks reconcile data and calculations. They do not audit a vendor’s underlying records. AI tools assisted with research organization, coding and drafting. The cover is an AI-generated illustration.

> Ibrahim · Independent research · Information Systems, Universitas Pembangunan Nasional “Veteran” Yogyakarta · 29 December 2026.

-- SQLite. All monetary values in full currency units. _pct = percent, _pp = percentage points.
-- Pre-aggregate reported activities before linking to financial amounts.
CREATE VIEW annual_performance AS
WITH activities AS (
  SELECT financial_key, COUNT(*) AS reported_events,
         COUNT(implementation_year) AS known_start_years,
         SUM(adoption_stage = 'Produksi klien') AS client_production_events
  FROM ai_events WHERE financial_key IS NOT NULL
  GROUP BY financial_key
), base AS (
  SELECT financial_key, company_id, company_name, fiscal_year, fiscal_end, currency,
         revenue, operating_income, net_income, employee_count, headcount_basis,
         acquisition_note, impairment_usd, ai_coverage, ai_services_revenue_usd,
         100.0 * operating_income / revenue AS margin,
         1.0 * revenue / NULLIF(employee_count, 0) AS rpe
  FROM financial_panel
), changes AS (
  SELECT *, LAG(revenue) OVER w AS previous_revenue,
         LAG(margin) OVER w AS previous_margin, LAG(rpe) OVER w AS previous_rpe
  FROM base WINDOW w AS (PARTITION BY company_id ORDER BY fiscal_year)
)
SELECT financial_key, company_id, company_name, fiscal_year, fiscal_end, currency,
       revenue, operating_income, net_income, employee_count, headcount_basis,
       ROUND(100.0 * (revenue / (1.0 * previous_revenue) - 1), 4) AS growth_pct,
       ROUND(margin, 4) AS operating_margin_pct,
       ROUND(margin - previous_margin, 4) AS margin_change_pp,
       ROUND(rpe, 2) AS revenue_per_employee,
       ROUND(100 * (rpe / previous_rpe - 1), 4) AS rpe_growth_pct,
       acquisition_note, impairment_usd, ai_coverage,
       COALESCE(reported_events, 0) AS reported_events,
       COALESCE(known_start_years, 0) AS known_start_years,
       COALESCE(client_production_events, 0) AS client_production_events,
       ai_services_revenue_usd,
       CASE WHEN currency='USD' THEN ROUND(100.0 * ai_services_revenue_usd / revenue, 4)
       END AS ai_services_share_pct
FROM changes LEFT JOIN activities USING (financial_key);

-- Compare year-end staffing with an estimate based on two consecutive closes.
-- Require all three consecutive counts for growth in the estimated series.
CREATE VIEW headcount_sensitivity AS
WITH levels AS (
  SELECT f.company_id, f.company_name, f.fiscal_year, f.currency, f.revenue,
         p.employee_count AS opening_count, f.employee_count AS closing_count,
         (p.employee_count + f.employee_count) / 2.0 AS estimated_count,
         f.revenue * 1.0 / NULLIF(f.employee_count, 0) AS closing_rpe,
         f.revenue * 2.0 / NULLIF(p.employee_count + f.employee_count, 0) AS estimated_rpe
  FROM financial_panel f LEFT JOIN financial_panel p
    ON p.company_id=f.company_id AND p.fiscal_year=f.fiscal_year-1
), changes AS (
  SELECT a.*, 100*(a.closing_rpe/NULLIF(b.closing_rpe,0)-1) AS closing_growth,
         100*(a.estimated_rpe/NULLIF(b.estimated_rpe,0)-1) AS estimated_growth
  FROM levels a LEFT JOIN levels b ON a.company_id=b.company_id
    AND a.currency=b.currency AND b.fiscal_year=a.fiscal_year-1
)
SELECT company_id, company_name, fiscal_year, currency, revenue,
       opening_count, closing_count, estimated_count,
       ROUND(closing_rpe,2) AS closing_rpe, ROUND(estimated_rpe,2) AS estimated_rpe,
       ROUND(closing_growth,4) AS closing_growth_pct,
       ROUND(estimated_growth,4) AS estimated_growth_pct,
       ROUND(closing_growth-estimated_growth,4) AS gap_pp
FROM changes;

-- Five compounding intervals. No interpolation for missing worker counts.
CREATE VIEW company_trends AS
SELECT a.company_id, a.company_name, a.currency,
       a.revenue AS revenue_2020, b.revenue AS revenue_2025,
       ROUND(100 * (POWER(1.0*b.revenue/a.revenue, 1.0/5) - 1), 4) AS revenue_cagr_pct,
       b.growth_pct AS growth_2025_pct,
       b.operating_margin_pct AS margin_2025_pct,
       ROUND(100.0*b.operating_income/b.revenue - 100.0*a.operating_income/a.revenue, 4)
         AS margin_change_2020_2025_pp,
       b.revenue_per_employee AS rpe_2025, b.headcount_basis AS basis_2025,
       b.rpe_growth_pct AS rpe_growth_2025_pct,
       ROUND(100 * ((1.0*b.revenue/b.employee_count)/(1.0*a.revenue/a.employee_count)-1), 4)
         AS rpe_change_2020_2025_pct
FROM annual_performance a JOIN annual_performance b USING (company_id, currency)
WHERE a.fiscal_year=2020 AND b.fiscal_year=2025;

-- Report counts measure coverage, not adoption rates.
CREATE VIEW ai_reporting AS
SELECT report_year, adoption_stage, link_status, COUNT(*) AS event_count,
       COUNT(DISTINCT company_id) AS organizations_in_group,
       COUNT(implementation_year) AS known_start_years
FROM ai_events GROUP BY report_year, adoption_stage, link_status;

-- Preserve qualifiers. One row per metric, or one placeholder if no metric is available.
CREATE VIEW indonesia_events AS
SELECT e.event_id, e.company_name, e.report_year, e.implementation_year,
       e.initiative, e.adoption_stage, e.notes, e.source_id AS event_source,
       m.metric_id, m.metric, m.value, m.upper_value, m.value_unit, m.qualifier,
       m.measurement_year, m.source_id AS metric_source
FROM ai_events e LEFT JOIN ai_outcomes m USING (event_id)
WHERE e.country='Indonesia';

-- Match only the explicitly linked before/after CSAT observations.
CREATE VIEW csat_comparison AS
WITH matched AS (
  SELECT m.event_id, m.source_id, m.qualifier, m.value
  FROM ai_outcomes m JOIN client_satisfaction c
    ON c.shared_metric_id=m.metric_id AND c.source_id=m.source_id
  WHERE c.unit='CSAT' AND c.value=m.value
)
SELECT event_id, source_id, ROUND(100*a.value, 2) AS before_pct,
       ROUND(100*b.value, 2) AS after_pct, ROUND(100*(b.value-a.value), 2) AS change_pp
FROM matched a JOIN matched b USING (event_id,source_id)
WHERE a.qualifier='Sebelum' AND b.qualifier='Sesudah';

CREATE VIEW case_review AS
SELECT c.case_id, c.company_name, c.reference_year, c.country, c.previous_bpo_provider,
       c.replacement_type, c.confirmation_status, e.adoption_stage, c.source_id, s.source_url
FROM replacement_cases c LEFT JOIN ai_events e USING (event_id)
JOIN sources s ON s.source_id=c.source_id;

CREATE VIEW staffing_evidence AS
SELECT w.id, w.survey_year, w.metric, w.status, ROUND(100*w.value, 2) AS value_pct,
       w.sample_size, w.limitations, w.source_id, s.publisher
FROM workforce_outcomes w JOIN sources s USING (source_id);

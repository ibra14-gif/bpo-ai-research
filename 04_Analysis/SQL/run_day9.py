"""Build a local SQLite database and export Day 9 views. Python 3.10+ and Node 24."""
import csv
import json
import math
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory, NamedTemporaryFile

HERE = Path(__file__).resolve().parent
CLEAN = HERE.parents[1] / '03_Data' / 'Clean'
KEYS = dict(financial_panel='financial_key', sources='source_id', ai_events='event_id',
            ai_outcomes='metric_id', client_satisfaction='research_id',
            replacement_cases='case_id', workforce_outcomes='id')
INTEGERS = set('''fiscal_year revenue operating_income net_income employee_count
employee_lower_bound impairment_usd ai_records ai_services_revenue_usd report_year
implementation_year measurement_year sample_size start_year end_year reference_year
publication_year'''.split())
REALS = set('''operating_margin revenue_growth revenue_per_employee automation_rate
productivity_change cost_savings value upper_value satisfaction_rate'''.split())
ORDER = dict(headcount_sensitivity='company_id,fiscal_year', annual_performance='company_id,fiscal_year', company_trends='revenue_cagr_pct DESC',
             ai_reporting='report_year,adoption_stage,link_status', indonesia_events='event_id,metric_id',
             csat_comparison='event_id', case_review='case_id', staffing_evidence='id')

# Use SQLite in Node to avoid a dependency on the Python SQLite DLL.
ENGINE = """
const {DatabaseSync} = require('node:sqlite');
const input = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
const db = new DatabaseSync(process.argv[1]);
db.exec('BEGIN');
for (const [name, table] of Object.entries(input.tables)) {
  db.exec('CREATE TABLE '+name+' ('+table.schema+') STRICT');
  const stmt = db.prepare('INSERT INTO '+name+' VALUES ('+table.rows[0].map(()=>'?').join(',')+')');
  for (const row of table.rows) stmt.run(...row);
}
db.exec(input.sql);
db.exec('COMMIT');
const results = {};
for (const [name, order] of Object.entries(input.order))
  results[name] = db.prepare('SELECT * FROM '+name+' ORDER BY '+order).all();
db.close();
process.stdout.write(JSON.stringify(results));
"""


def load(name, key):
    with (CLEAN / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        types = [int if c in INTEGERS else float if c in REALS else str for c in columns]
        rows = [[cast(row[c]) if row[c] else None for c, cast in zip(columns, types)]
                for row in reader]
    schema = []
    for col, cast in zip(columns, types):
        if not col.isidentifier():
            raise ValueError(col)
        definition = col + ' ' + {int: 'INTEGER', float: 'REAL', str: 'TEXT'}[cast]
        if col == key:
            definition += ' PRIMARY KEY'
        elif col in ('source_id', 'event_id', 'financial_key', 'shared_metric_id'):
            definition += ' REFERENCES ' + dict(source_id='sources', event_id='ai_events',
                                                financial_key='financial_panel',
                                                shared_metric_id='ai_outcomes')[col]
        schema.append(definition)
    return dict(schema=', '.join(schema), rows=rows)


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def verify(results):
    with (CLEAN / 'financial_panel.csv').open(encoding='utf-8-sig', newline='') as f:
        panel = {r['financial_key']: r for r in csv.DictReader(f)}
    annual = results['annual_performance']
    check(len(annual) == len(panel) == len({r['financial_key'] for r in annual}) == 30, 'grain')
    for r in annual:
        p = panel[r['financial_key']]
        for key in ('revenue', 'net_income', 'operating_income'):
            check(r[key] == int(p[key]), (key, r['financial_key']))
        check(r['reported_events'] == int(p['ai_records']), r['financial_key'])
        for col, raw, scale in [('growth_pct', 'revenue_growth', 100),
                                ('operating_margin_pct', 'operating_margin', 100),
                                ('revenue_per_employee', 'revenue_per_employee', 1)]:
            actual = r[col]
            tolerance = 0.005001 if scale == 1 else 0.000051
            check(actual is None if not p[raw] else actual is not None and
                  math.isclose(actual, float(p[raw])*scale, abs_tol=tolerance), (p['financial_key'], col))
    sensitivity = results['headcount_sensitivity']
    check(len(sensitivity) == len(annual), 'headcount coverage')
    for a, s in zip(annual, sensitivity):
        check(s['closing_growth_pct'] == a['rpe_growth_pct'], 'original growth')
        company, year = s['company_id'], s['fiscal_year']
        counts = [panel.get(f'{company}-{year-i}', {}).get('employee_count') for i in range(3)]
        if not all(counts):
            check(s['estimated_growth_pct'] is None and s['gap_pp'] is None, (company,year))
        else:
            end, start, prior = map(int, counts)
            ratio = s['revenue'] / int(panel[f'{company}-{year-1}']['revenue'])
            growth = 100 * (ratio * (start+prior) / (end+start) - 1)
            check(abs(s['estimated_growth_pct']-growth)<0.000051, (company,year))
            check(abs(s['gap_pp']-(100*(ratio*start/end-1)-growth))<0.000051,'gap')
    check(len(results['company_trends']) == 5, 'companies')
    for r in results['company_trends']:
        growth = (r['revenue_2025']/r['revenue_2020'])**0.2 - 1
        check(abs(growth*100-r['revenue_cagr_pct']) < 0.000051, 'CAGR')
    check(sum(r['event_count'] for r in results['ai_reporting']) == 18, 'events')
    check(sum(r['reported_events'] for r in annual) == 13, 'linked events')
    check(len({r['event_id'] for r in results['indonesia_events']}) == 3, 'Indonesia')
    check([r['change_pp'] for r in results['csat_comparison']] == [9.8], 'CSAT')
    check(len(results['case_review']) == 9 and len(results['staffing_evidence']) == 7, 'cases')


def main():
    tables = {n: load(n, k) for n, k in KEYS.items()}
    payload = dict(tables=tables, order=ORDER, sql=(HERE / 'day9.sql').read_text(encoding='utf8'))
    out = HERE / 'results'
    out.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=HERE) as tmp:
        db = Path(tmp) / 'day9.sqlite'
        process = subprocess.run(['node', '-e', ENGINE, str(db)], check=True,
                                 input=json.dumps(payload).encode(), stdout=subprocess.PIPE)
        results = json.loads(process.stdout)
        verify(results)
        for name, rows in results.items():
            file = Path(tmp) / (name + '.csv')
            with file.open('w', encoding='utf8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
                writer.writeheader()
                writer.writerows(rows)
        for file in [db, *Path(tmp).glob('*.csv')]:
            folder = HERE if file == db else out
            # Keep the destination folder's access rights on Windows.
            with NamedTemporaryFile(dir=folder, delete=False) as copy:
                copy.write(file.read_bytes())
            Path(copy.name).replace(folder / file.name)
    print('PASS', {k: len(v) for k, v in results.items()})


if __name__ == '__main__':
    main()

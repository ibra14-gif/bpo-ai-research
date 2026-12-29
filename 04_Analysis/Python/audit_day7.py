"""Audit internal Day 7. Run with Python 3.10+ from any directory."""
import csv
from collections import Counter
from math import isclose
from zipfile import ZipFile
import xml.etree.ElementTree as ET
from pathlib import Path
import re

def sheets(path):
    with ZipFile(path) as z:
        def xml(name):
            return ET.fromstring(z.read('xl/' + name + '.xml'))
        strings = [''.join(si.itertext()) for si in xml('sharedStrings')]
        for i, sheet in enumerate(xml('workbook').find('{*}sheets'), 1):
            rows = []
            for row in xml(f'worksheets/sheet{i}').find('{*}sheetData'):
                values = {'_row': row.get('r')}
                for c in row:
                    v = c.findtext('{*}v')
                    if v is not None:
                        values[re.sub('[0-9]', '', c.get('r'))] = strings[int(v)] if c.get('t') == 's' else v
                if len(values) > 1:
                    rows.append(values)
            yield sheet.get('name'), rows

DATA = Path(__file__).resolve().parents[2] / '03_Data'


def read(name, raw=False):
    path = DATA / ('Raw' if raw else 'Processed') / (name + '.csv')
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def index(rows, *keys):
    result = {}
    for row in rows:
        key = tuple(row[k] for k in keys)
        if not all(key) or key in result or None in row or None in row.values():
            raise ValueError(f'Invalid key or row: {keys} {key}')
        result[key[0] if len(key) == 1 else '-'.join(key)] = row
    return result


def check(ok, *detail):
    if not ok:
        errors.append(detail)


def equal(actual, expected, *detail):
    check(actual == '' if expected is None else bool(actual) and
          isclose(float(actual), expected, rel_tol=1e-10, abs_tol=1e-12),
          *detail, actual, expected)


errors = []
book = DATA / 'Evidence_Matrix/BPO_Research_Evidence_Matrix.xlsx'
tabs = dict(sheets(book))
evidence = index(tabs['02_Evidence_Matrix'][3:], 'B')
sources = index(tabs['03_Source_Register'][3:], 'B')
check(set(evidence) == {f'E{i:03}' for i in range(1, 81)}, 'Evidence IDs')
for key, row in evidence.items():
    check(row['I'] in sources and row['H'] == 'Terverifikasi', key, row['I'])
print('Matrix', len(evidence), 'registered', len(sources),
      'cited', len(set(r['I'] for r in evidence.values())),
      Counter(r['N'] for r in evidence.values()))
with ZipFile(book) as z:
    rel = ET.fromstring(z.read('xl/worksheets/_rels/sheet3.xml.rels'))
    urls = {r.get('Id'): r.get('Target') for r in rel}
    sheet = ET.fromstring(z.read('xl/worksheets/sheet3.xml'))
    href = {el.get('ref'): urls[next(v for k,v in el.items() if k.endswith('}id'))]
            for el in sheet.findall('.//{*}hyperlink')}
    links = {r['B']: href.get('H'+r['_row']) for r in sources.values()}

registry = {}
for file in ['ai_source_register', 'day6_sources']:
    for sid, row in index(read(file, True), 'source_id').items():
        url = row['source_url']
        check(registry.setdefault(sid, url) == url, sid, 'register conflict')
        check(links.get(sid) == url, sid, 'matrix URL', links.get(sid), url)

fy = ['company_id', 'fiscal_year']
raw = index(read('company_financial_inputs', True), *fy)
fin = index(read('company_financial_performance'), *fy)
panel = index(read('ai_financial_panel'), *fy)
companies = ['TP', 'CNXC', 'G', 'TTEC', 'TASK']
check(raw.keys() == fin.keys() == panel.keys() ==
      {f'{c}-{y}' for c in companies for y in range(2020, 2026)}, 'FY coverage')
events = index(read('ai_adoption_implementation'), 'event_id')
metrics = index(read('ai_outcomes'), 'metric_id')
cases = index(read('ai_replacement_cases'), 'case_id')
clients = index(read('client_satisfaction'), 'research_id')
staff = index(read('workforce_outcomes'), 'id')
for table in [events, metrics, cases, clients, staff]:
    for key, r in table.items():
        check(registry.get(r['source_id']) == r['source_url'], key, 'URL')
        if r.get('secondary_url'):
            check(r['secondary_url'] in registry.values(), key, 'secondary URL')
        if table is metrics or r.get('event_id'):
            check(r['event_id'] in events, key, 'event')
        if r.get('unit') in ('Proporsi', 'CSAT', 'Skor %', 'Persen') or table is staff:
            check(0 <= float(r['value']) <= 1, key, 'range')
for eid, r in events.items():
    k = r['company_id'] + '-' + r['report_year']
    check(r['financial_key'] == (k if k in fin else ''), eid, 'financial_key')
for key, r in fin.items():
    p = panel[key]
    check(raw[key].items() <= r.items(), key, 'raw input')
    rev = int(r['revenue'])
    prev = fin.get(r['company_id'] + '-' + str(int(r['fiscal_year']) - 1))
    equal(r['operating_margin'], int(r['operating_income']) / rev, key, 'margin')
    equal(r['revenue_growth'], rev / int(prev['revenue']) - 1 if prev else None, key, 'growth')
    bounded = r['employee_basis'] == '>'
    check(bool(r['employee_lower_bound']) == bounded and bool(r['employee_count']) != bounded, key, 'staff')
    equal(r['revenue_per_employee'], None if bounded else rev / int(r['employee_count']), key, 'RPE')
    check(p['currency'] == r['currency'] and int(p['revenue']) == rev, key, 'panel')
    equal(p['operating_margin'], float(r['operating_margin']), key, 'panel margin')
    ids = sorted(i for i, ev in events.items() if ev['financial_key'] == key)
    check(sorted(p['ai_ids'].split()) == ids and int(p['ai_records']) == len(ids), key, 'events')

for i, company in enumerate(companies):
    r = fin[company + '-2025']
    for j, field in enumerate(['revenue', 'operating_income']):
        e = evidence[f'E{48+2*i+j:03}']
        equal(e['E'], int(r[field])/1e6, company, field)
        check(e['F'] == 'Juta ' + r['currency'], company, 'units')
for start, rows in [(60, [metrics[f'M{i:03}'] for i in [4,12,13,16,17,2,3,7,14,8,9]]),
                    (71, [clients['R03'], clients['R16']]),
                    (73, [staff[f'W{i:02}'] for i in range(1,6)]),
                    (79, [staff['W06'], staff['W07']])]:
    for n, row in enumerate(rows, start):
        item = evidence[f'E{n:03}']
        equal(item['E'], float(row['value']), n, 'value')
        check(item['I'] == row['source_id'], n, 'source')
for m, c in [('M008', 'R13'), ('M009', 'R14')]:
    equal(metrics[m]['value'], float(clients[c]['value']), m, c)
    check(metrics[m]['source_id'] == clients[c]['source_id'], m, c, 'source')
print('Registered CSV sources', len(registry))
for table, field in [(fin,'employee_basis'), (panel,'ai_records'), (events,'implementation_year'),
                     (metrics,'unit'), (clients,'unit'), (cases,'full_vendor_replacement_confirmed'),
                     (staff,'source_id')]:
    print(len(table), field, Counter(r[field] for r in table.values()))
for issue in errors:
    print('FAIL', *issue)
if errors:
    raise SystemExit(1)
print('PASS: internal consistency only')


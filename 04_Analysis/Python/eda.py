"""Run with Python 3.10+ to regenerate an executed, portable notebook."""
import contextlib, io, json
from pathlib import Path

here = Path(__file__).resolve().parent
cells, env, counter = [], {}, 0
def md(s):
    cells.append(dict(cell_type='markdown',source=s,metadata={}))
def run(s):
    global counter
    counter += 1
    outputs = []
    def show(svg):
        outputs.append(dict(output_type='display_data',metadata={},data={'image/svg+xml':svg}))
    env['show'] = show
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(s, env)
    if buf.getvalue():
        outputs.append(dict(output_type='stream', name='stdout',text=buf.getvalue()))
    cells.append(dict(cell_type='code',source=s,execution_count=counter,metadata={},outputs=outputs))

md("""# BPO and AI · exploratory analysis
Ibrahim / FY2020–2025. Start in the repository or notebook directory. Run the SQL build first if the inputs change. Percentage values in SQL are already scaled. A blank observation stays missing.""")
run("""import csv, statistics as st
from pathlib import Path
root = next(d for d in [Path.cwd(), *Path.cwd().parents] if (d/'03_Data').is_dir())
def load(path):
    with (root/path).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
rows = load('04_Analysis/SQL/results/annual_performance.csv')
firms = sorted({r['company_id'] for r in rows})
assert len(rows)==len({r['financial_key'] for r in rows})==30
series = {c:sorted([r for r in rows if r['company_id']==c],key=lambda r:r['fiscal_year']) for c in firms}
for c,rs in series.items():
    assert [int(r['fiscal_year']) for r in rs]==list(range(2020,2026))
    print(c,rs[0]['currency'],len(rs),'years,',sum(bool(r['revenue_per_employee']) for r in rs),'worker ratios')
if 'show' not in globals():
    from IPython.display import display, SVG
    def show(s): display(SVG(s))""")
md('## Three comparisons\nIndices use each group’s own 2020 level. Gaps show missing headcounts, including the 2023 TTEC observation. A ratio based on closing headcount is sensitive to hiring and acquisitions.')
run("""def chart(key,title,lo,step):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="790" height="332" font-family="Arial" font-size="13"><rect width="100%" height="100%" fill="white"/><text x="15" y="24" fill="#113840" font-size="17">{title}</text>'
    def y(v): return 278-(v-lo)*210/(step*5)
    for t in range(6):
        v=lo+t*step
        s+=f'<path d="M55 {y(v)}H750" stroke="#d2dede"/><text x="12" y="{y(v)+4}">{v}</text><text x="{53+t*134}" y="309">{2020+t}</text>'
    for i,c in enumerate(firms):
        color=['#264e86','#b44721','#007263','#8c4583','#896400'][i]
        s+=f'<text x="{65+i*132}" y="50" font-weight="bold" fill="{color}">{series[c][0]["company_name"]}</text>'
        prev=None
        for j,r in enumerate(series[c]):
            if not r[key]:
                prev=None
                continue
            v=float(r[key])*(100/float(series[c][0][key]) if key!='operating_margin_pct' else 1)
            point=f'{68+134*j} {y(v)}'
            if prev: s+=f'<path stroke="{color}" stroke-width="2" d="M{prev}L{point}"/>'
            s+=f'<circle cx="{68+134*j}" cy="{y(v)}" r="3.5" fill="{color}"/>'
            prev=point
    show(s+'</svg>')
chart('revenue','Revenue index (2020 = 100)',50,40)
chart('operating_margin_pct','Operating margin (%)',-10,5)
chart('revenue_per_employee','Revenue per employee (2020 = 100)',60,20)""")
md('## Do revenue growth and changes in operating margin move together?\nPearson correlation across paired annual observations. Test sensitivity to removing rows flagged for acquisitions or impairments, and to leaving out each firm. The repeated observations share firms and economic conditions.')
run("""def corr(rs):
    pairs=[(float(r['growth_pct']),float(r['margin_change_pp'])) for r in rs if r['growth_pct'] and r['margin_change_pp']]
    return len(pairs), round(st.correlation(*zip(*pairs)),3)
print('All (n, r)',corr(rows))
print('Without flagged rows',corr([r for r in rows if not r['acquisition_note'] and not r['impairment_usd']]))
for c in firms: print('Without',c,corr([r for r in rows if r['company_id']!=c]))""")
md('## Review unusual years\nRank absolute changes in margin in percentage points. Review disclosures before excluding any observations.')
run("""for r in sorted((r for r in rows if r['margin_change_pp']),key=lambda r:-abs(float(r['margin_change_pp'])))[:5]:
    print(r['financial_key'],r['margin_change_pp'],'pp',r['impairment_usd'] or 'no impairment flag',r['acquisition_note'])""")
md('## TaskUs: how much does the headcount measure matter?\nUse the previous December count as the opening estimate. Averaging the opening and closing counts gives each endpoint equal weight. Monthly staffing and hours worked remain unknown.')
run("""task = {int(r['fiscal_year']): r for r in series['TASK']}
sensitivity = load('04_Analysis/SQL/results/headcount_sensitivity.csv')
sql = next(r for r in sensitivity if r['company_id']=='TASK' and r['fiscal_year']=='2025')
rates = []
for year in (2024, 2025):
    start = int(task[year-1]['employee_count'])
    end = int(task[year]['employee_count'])
    revenue = int(task[year]['revenue'])
    rates.append([revenue/end, revenue/((start+end)/2)])
    print(f'FY{year} | closing {end:,} | estimated mean {(start+end)/2:,.0f} | USD per employee {rates[-1][0]:,.2f} vs {rates[-1][1]:,.2f}')
closing, estimated = [100*(new/old-1) for old,new in zip(*rates)]
gap = closing - estimated
for field, value in zip(['closing_growth_pct','estimated_growth_pct','gap_pp'], [closing,estimated,gap]):
    assert abs(float(sql[field])-value)<0.000051
print(f'Growth: {closing:.4f}% vs {estimated:.4f}%. Difference: {gap:.4f} percentage points.')""")
md('Both methods show growth. The size depends on the staffing measure. Neither calculation isolates changes in individual productivity or the effect of AI.')
md('## Is there an AI treatment date?')
run("""events=load('03_Data/Clean/ai_events.csv')
linked=[e for e in events if e['financial_key']]
print('Linked activities',len(linked),'known dates',sum(bool(e['implementation_year']) for e in linked))
print('Firm-years without a report',sum(r['ai_coverage']=='no_record' for r in rows))
for r in series['TASK'][-3:]: print(r['fiscal_year'], r['ai_services_share_pct'],'% AI Services share, events',r['reported_events'])""")
md('TaskUs announced its Agentic AI Consulting Practice in 2025 (AI018). The launch and USD 214.2 million in AI Services revenue describe services for clients. Neither establishes when staff began using AI. Without timing or comparable exposure, the panel cannot identify an AI effect.')
for i,c in enumerate(cells): c['id']=f'bpo-{i:02}'
here.joinpath('BPO_EDA.ipynb').write_text(json.dumps(dict(cells=cells,nbformat=4,nbformat_minor=5,metadata={'kernelspec':{'name':'python3','language':'python','display_name':'Python 3'}}),ensure_ascii=False,indent=1),encoding='utf8')
for c in cells:
    for o in c.get('outputs',[]): print(o.get('text',''))

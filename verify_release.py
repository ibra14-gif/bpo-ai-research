"""Offline checks for the published snapshot. Run from the project root."""
from pathlib import Path
import json, re, csv, zipfile
import xml.etree.ElementTree as ET

def check(test, message):
    if not test:
        raise ValueError(message)

def read(p):
    return Path(p).read_text(encoding='utf-8-sig')

def rows(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

for name in ('README.md','index.html','06_Visualization/README.md','04_Analysis/Business_Analysis.md','QA.md'):
    for href in re.findall(r'(?:\]\(|href="|src=")([^")]+)',read(name)):
        if not href.startswith(('http','#')):
            check((Path(name).parent/href.split('#')[0]).is_file(),href)
annual=rows('04_Analysis/SQL/results/annual_performance.csv')
check(len(annual)==30 and sum(bool(x['rpe_growth_pct']) for x in annual)==22,'annual')
check(sum(int(x['reported_events']) for x in annual)==13,'events')
events=rows('03_Data/Clean/ai_events.csv')
linked=[r for r in events if r['link_status']=='linked']
check(len(events)==18 and len(linked)==13 and len({r['financial_key'] for r in linked})==9,'AI coverage')
check(not any(r['implementation_year'] for r in linked),'confirmed start years')
launch=next(r for r in linked if r['event_id']=='AI018')
check(launch['financial_key']=='TASK-2025' and launch['source_id']=='S52' and launch['adoption_stage']=='Peluncuran','TaskUs launch')
check(sum(int(r['reported_events'])==0 for r in annual)==21,'unmatched years')
staffing=rows('04_Analysis/SQL/results/headcount_sensitivity.csv')
check(len(staffing)==30,'sensitivity rows')
task={r['fiscal_year']:r for r in staffing if r['company_id']=='TASK'}
check([int(task[y]['estimated_count']) for y in ['2024','2025']]==[53600,62250],'TaskUs estimates')
check([float(task['2025'][k]) for k in ('closing_growth_pct','estimated_growth_pct','gap_pp')]==[7.1469,2.4223,4.7246],'TaskUs sensitivity')
check(all(not r['estimated_growth_pct'] for r in staffing if r['fiscal_year']<'2022'),'insufficient staffing history')
trends=rows('04_Analysis/SQL/results/company_trends.csv')
check(max(trends,key=lambda r:float(r['revenue_cagr_pct']))['company_id']=='TASK','growth')
check(max(trends,key=lambda r:float(r['margin_2025_pct']))['company_id']=='G','margin')
nb=json.loads(read('04_Analysis/Python/BPO_EDA.ipynb'))
figures=[o['data']['image/svg+xml'] for c in nb['cells'] for o in c.get('outputs',[]) if 'data' in o]
check(len(figures)==3,'EDA')
for fig in figures: ET.fromstring(fig)
for name,expected in [('Research_Report',17),('Executive_Summary',1)]:
    pdf=Path('07_Final_Report',name+'.pdf').read_bytes()
    check(len(re.findall(rb'/Type\s*/Page\b',pdf))==expected,name)
with zipfile.ZipFile('08_Presentation/Executive_Deck.pptx') as deck:
    check(deck.testzip() is None,'PPTX archive')
    slides=[p for p in deck.namelist() if re.fullmatch('ppt/slides/slide[0-9]+.xml',p)]
    check(len(slides)==11,'deck count')
    for i in range(1,12):
        s=ET.fromstring(deck.read(f'ppt/notesSlides/notesSlide{i}.xml'))
        check(len(s.findall('.//{*}buChar'))==2 and 'Sources' in ''.join(s.itertext()),i)
with zipfile.ZipFile('04_Analysis/Excel/Contract_Model.xlsx') as z:
    check(z.testzip() is None,'model archive')
    formulas=0
    for i in range(1,4):
        s=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
        cells=s.findall('.//{*}c')
        for c in cells:
            if c.find('{*}f') is not None:
                formulas+=1
                check(c.get('t')!='e' and c.findtext('{*}v') is not None,c.get('r'))
        if i==1:
            values={c.get('r'):c.findtext('{*}v') for c in cells}
            for j,(a,q) in enumerate([(0,1),(.2,.95),(.2,.85),(.4,.95)]):
                cost=700*(1-a)+150+40*(a>0)+200*a
                for k,rev in enumerate((1000*(1-a),950*q,400+500*q)):
                    cell='CDEF'[j]+str(12+k)
                    check(abs(float(values[cell])-(rev-cost))<1e-6,cell)
    check(formulas==206,formulas)
bi=Path('06_Visualization/Power_BI')
model=json.loads(read(bi/'BPO.SemanticModel/model.bim'))['model']
fields={t['name']:{c['name'] for c in t['columns']} for t in model['tables']}
pages=bi/'BPO.Report/definition/pages'
order=json.loads(read(pages/'pages.json'))['pageOrder']
check(len(order)==3,'pages')
for p in order:
    visuals=list((pages/p).glob('visuals/*/visual.json'))
    check(len(visuals)==3,p)
    for v in visuals:
        for role in json.loads(read(v))['visual']['query']['queryState'].values():
            for item in role['projections']:
                field=item['field']
                if 'Aggregation' in field: field=field['Aggregation']['Expression']
                col=field['Column']
                check(col['Property'] in fields[col['Expression']['SourceRef']['Entity']],v)
posts=Path('09_LinkedIn_Content')
release=posts/'Post_01_AI_Savings'/'Ready_EN'
carousel=(release/'Who_captures_the_value_of_AI.pdf').read_bytes()
check(len(re.findall(rb'/Type\s*/Page\b',carousel))==8,'LinkedIn page count')
caption=read(release/'Caption.txt')
source=read(release.parent/'Source/Carousel_EN.html')
v={k:float(x) for k,x in values.items() if k in {'C8','D8','C9','D9','C12','D12','D13','E13'}}
check(v['C9']-v['D9']==200 and v['C8']-v['D8']==60,'monthly savings')
check(v['D13']-v['E13']==95,'acceptance difference')
check(f"{100*(1-v['D12']/v['C12']):.1f}%" in source,'contribution decline')
check(all(f'IDR {n} million' in caption for n in (200,60,150,10,95)), 'caption')
indo=release.parent/'Ready_ID'
pdf_id=(indo/'Siapa_yang_Menikmati_Penghematan_AI.pdf').read_bytes()
check(len(re.findall(rb'/Type\s*/Page\b',pdf_id))==8,'Indonesian page count')
caption_id=read(indo/'Caption.txt')
check(all(f'Rp{n} juta' in caption_id for n in (200,60,150,10,95)), 'Indonesian caption')
check(f"{100*(1-v['D12']/v['C12']):.1f}%".replace('.',',') in read(release.parent/'Source/Carousel_ID.html'),'Indonesian contribution decline')
check(re.findall(r'https://\S+',caption)==re.findall(r'https://\S+',caption_id),'caption URLs')
for link in re.findall(r'\]\(([^)]+)\)',read(posts/'Posts.md')):
    check((posts/link).exists(),link)
for post in posts.glob('Post_*'):
    for html in (post/'Source').glob('*.html'):
        for image in re.findall(r'<img src="([^"]+)"', read(html)):
            check((html.parent/image).is_file(),image)
    for folder in post.glob('Ready_*'):
        check(len(list(folder.glob('*.pdf')))==1,folder)
        check(read(folder/'Caption.txt').strip(),folder)
for lang in ('EN','ID'):
    folder=posts/'Post_02_TaskUs'/('Ready_'+lang)
    check(len(re.findall(rb'/Type\s*/Page\b',next(folder.glob('*.pdf')).read_bytes()))==6,folder)
    text=read(folder/'Caption.txt').replace(',','.')
    check('7.15%' in text and '2.42%' in text and 'dashboard#headcount' in text,folder)
    source=read(folder.parent/'Source'/f'Carousel_{lang}.html').replace(',','.')
    check(all(pct in source for pct in ['7.15%','2.42%','16.1%']),folder)
    folder=posts/'Post_03_AI_Adoption'/('Ready_'+lang)
    check(len(re.findall(rb'/Type\s*/Page\b',next(folder.glob('*.pdf')).read_bytes()))==6,folder)
    text=read(folder/'Caption.txt').replace(',','.')
    check('214.2' in text and '18.1%' in text and '13' in text and 'https://bpo-ai-research.vercel.app/dashboard#evidence' in text,folder)
    folder=posts/'Post_04_Repeat_Calls'/('Ready_'+lang)
    check(len(re.findall(rb'/Type\s*/Page\b',next(folder.glob('*.pdf')).read_bytes()))==6,folder)
    text=read(folder/'Caption.txt')
    source=read(folder.parent/'Source'/f'Carousel_{lang}.html')
    check('52%' in source and '250' in source and 'https://bpo-ai-research.vercel.app/research.pdf#page=9' in text,folder)
    check(not re.search(r'\b(toko|store)\b',source+text,re.I),folder)
    folder=posts/'Post_05_Indonesia_Pilot'/('Ready_'+lang)
    check(len(re.findall(rb'/Type\s*/Page\b',next(folder.glob('*.pdf')).read_bytes()))==6,folder)
    text=read(folder/'Caption.txt').replace(',','.')
    check(all(v in text for v in ['102.5','902.5','800','95%','85%','https://bpo-ai-research.vercel.app/dashboard#simulator']),folder)
    source=read(folder.parent/'Source'/f'Carousel_{lang}.html').replace('.',',')
    check('8,421' in source and '8,422' in source,folder)
    for post in posts.glob('Post_0[2-5]*'):
        story=read(post/'Source'/f'Carousel_{lang}.html')
        copy=read(post/f'Ready_{lang}/Caption.txt')
        check('undefined' not in story and story.count('<section')==6,post)
        check(100<=len(copy.split())<=150 and copy.count('https://')==1,post)
thresholds=rows('04_Analysis/Python/pricing_thresholds.csv')
check([r['scenario'] for r in thresholds]==['Manual','Pilot','Rework','Scale'],'pricing scenarios')
for col,r in zip('CDEF',thresholds):
    n=int(values[col+'7'])
    cost,staff,outcome=[round(float(values[col+str(k)])*1_000_000) for k in [8,9,10]]
    check([int(x) for x in list(r.values())[1:]]==[
        n,cost,staff,outcome,outcome-staff,outcome-round(float(values['C9'])*1_000_000),
        (staff-1)//n, (staff+n-1)//n, (cost+n-1)//n, (cost+round(float(values['C12'])*1_000_000)+n-1)//n
    ],r['scenario'])
print('PASS: links, SQL snapshot, notebook charts, PDF pages, slide notes, workbook formulas and scenarios, Power BI field references and LinkedIn figures.')

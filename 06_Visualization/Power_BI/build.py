"""Generate a portable import snapshot with Power BI project and PBIR report definitions."""
from pathlib import Path
import json,csv,hashlib
base=Path(__file__).resolve().parent
repo=base.parents[1]
def load(name):
    with (repo/'04_Analysis/SQL/results'/f'{name}.csv').open(encoding='utf8') as f:return list(csv.DictReader(f))
def uid(s):return hashlib.sha256(s.encode()).hexdigest()[:20]
def save(path,obj,schema=None):
    dest=base/path
    dest.parent.mkdir(parents=True,exist_ok=True)
    if schema:obj={'$schema':'https://developer.microsoft.com/json-schemas/fabric/item/'+schema+'/schema.json',**obj}
    dest.write_text(json.dumps(obj,indent=2,ensure_ascii=False),encoding='utf8')
r='BPO.Report/'
m='BPO.SemanticModel/'
d=r+'definition/'
save('BPO.pbip',dict(version='1.0',artifacts=[dict(report=dict(path='BPO.Report'))],settings=dict(enableAutoRecovery=True)))
save(r+'definition.pbir',dict(version='4.0',datasetReference=dict(byPath=dict(path='../BPO.SemanticModel'))),'report/definitionProperties/2.0.0')
save(m+'definition.pbism',dict(version='1.0',settings={}),'semanticModel/definitionProperties/1.0.0')
save(d+'version.json',dict(version='2.0.0'),'report/definition/versionMetadata/1.0.0')
save(d+'report.json',dict(themeCollection={}),'report/definition/report/2.0.0')
tables=[]
def table(name,fields,rows):
    cols=[]; names=[]; types=[]
    for f in fields:
        key,_,kind=f.partition('/')
        names.append(key)
        col=dict(name=key,sourceColumn=key,dataType='double' if kind else 'string',summarizeBy='none')
        types.append('nullable number' if kind else 'text')
        if kind:col['formatString']='0.00%' if kind=='pct' else '#,0.00'
        cols.append(col)
    def val(v):return 'null' if v==None else json.dumps(v,ensure_ascii=False)
    expr='#table(type table ['+', '.join(k+' = '+t for k,t in zip(names,types))+'], {'+',\n'.join('{'+', '.join(map(val,row))+'}' for row in rows)+'})'
    tables.append(dict(name=name,columns=cols,partitions=[dict(name=name,mode='import',source=dict(type='m',expression=expr))]))
def pct(v):return float(v)/100 if v else None
data=load('annual_performance')
sens={(r['company_id'],r['fiscal_year']):r for r in load('headcount_sensitivity')}
table('Performance',['Provider','FY','Currency','Growth/pct','Margin/pct','RevenuePerWorker/num','Basis','Coverage','ClosingGrowth/pct','TwoPointGrowth/pct'],[[x['company_name'],x['fiscal_year'],x['currency'],pct(x['growth_pct']),pct(x['operating_margin_pct']),float(x['revenue_per_employee']) if x['revenue_per_employee'] else None,x['headcount_basis'],x['ai_coverage'],pct(x['rpe_growth_pct']),pct(sens[x['company_id'],x['fiscal_year']]['estimated_growth_pct'])] for x in data])
table('Evidence',['Provider','Reported','Stage','Activity','Country','Source'],[[x[k] for k in ['company_name','report_year','adoption_stage','initiative','country','source_id']] for x in csv.DictReader((repo/'03_Data/Clean/ai_events.csv').read_text(encoding='utf8').splitlines())])
scenarios=[]
for scenario,share,accept in [('Manual',0,1),('Pilot',.2,.95),('Rework',.2,.85),('Scale',.4,.95)]:
    cost=700*(1-share)+150+40*(share>0)+200*share
    for contract,revenue in [('FTE',1000*(1-share)),('Outcome',950*accept),('Hybrid',400+500*accept)]:
        scenarios.append([scenario,contract,share,accept,revenue,cost,revenue-cost])
table('Illustration',['Scenario','Contract','Automation/pct','Acceptance/pct','Revenue/num','Cost/num','Contribution/num'],scenarios)
save(m+'model.bim',dict(name='BPO',compatibilityLevel=1600,model=dict(culture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',sourceQueryCulture='en-US',tables=tables)))
pages=[]
for t,title,filtercol,cat,measure,caption in zip(tables,['Group performance','AI reporting','Illustrative contracts'],['FY','Country','Scenario'],['Provider','Stage','Contract'],['Margin','Activity','Contribution'],['Average operating margin by provider across selected years','Reported activities by stage across selected markets','Monthly contribution in IDR millions, average across selected scenarios']):
    name=t['name'];page=uid(name);pages.append(page)
    path=d+'pages/'+page+'/'
    save(path+'page.json',dict(name=page,displayName=title,displayOption='FitToPage',height=720,width=1280),'report/definition/page/2.0.0')
    def projection(k,agg=None):
        col=dict(Column=dict(Expression=dict(SourceRef=dict(Entity=name)),Property=k))
        field=col if agg is None else dict(Aggregation=dict(Expression=col,Function=agg))
        return dict(field=field,queryRef=name+'.'+k if agg==None else ('Avg' if agg==1 else 'Count')+'('+name+'.'+k+')')
    def visual(kind,heading,x,y,w,h,z,**roles):
        v=uid(name+kind)
        def literal(value):return dict(expr=dict(Literal=dict(Value=value)))
        props=dict(show=literal('true'),text=literal("'"+heading+"'"))
        visual=dict(visualType=kind,query=dict(queryState={k:dict(projections=p) for k,p in roles.items()}),visualContainerObjects=dict(title=[dict(properties=props)]))
        save(path+'visuals/'+v+'/visual.json',dict(name=v,position=dict(x=x,y=y,width=w,height=h,z=z,tabOrder=z),visual=visual),'report/definition/visualContainer/2.1.0')
    visual('slicer','Filter by '+filtercol,20,15,260,305,0,Values=[projection(filtercol)])
    visual('clusteredBarChart',caption,300,15,955,305,1,Category=[projection(cat)],Y=[projection(measure,5 if name=='Evidence' else 1)])
    visual('tableEx',title+[' by fiscal year in reporting currency',' by publication year. A launch does not establish use.',' in IDR millions. Select a scenario above.'][len(pages)-1],20,340,1235,360,2,Values=[projection(c['name']) for c in t['columns']])
save(d+'pages/pages.json',dict(pageOrder=pages,activePageName=pages[0]),'report/definition/pagesMetadata/1.0.0')

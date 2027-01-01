from pathlib import Path
import csv,json
here=Path(__file__).resolve().parent
def read(name):
    with (here.parent/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
data=[read('04_Analysis/SQL/results/annual_performance.csv'),read('03_Data/Clean/ai_events.csv'),read('04_Analysis/SQL/results/headcount_sensitivity.csv')]
(here/'Dashboard.html').write_text((here/'dashboard_template.html').read_text(encoding='utf-8-sig').replace('DATA_PLACEHOLDER',json.dumps(data).replace('</','<\\/')),encoding='utf8')

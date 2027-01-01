"""Stage only the public portfolio and its downloads for a static deployment."""
from pathlib import Path
import json
import re
import shutil
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent
out = root / 'dist' / 'bpo-ai-research'
files = {
    '04_Analysis/Python/pricing_thresholds.csv': 'pricing-thresholds.csv',
    'index.html': 'index.html',
    '06_Visualization/Dashboard.html': 'dashboard.html',
    '07_Final_Report/headset.png': 'headset.png',
    '07_Final_Report/Research_Report.pdf': 'research.pdf',
    '07_Final_Report/Executive_Summary.pdf': 'brief.pdf',
    '08_Presentation/Executive_Deck.pptx': 'slides.pptx',
    '04_Analysis/Excel/Contract_Model.xlsx': 'contract-model.xlsx',
    '03_Data/Processed/BPO_AI_Adoption.xlsx': 'ai-activity-register.xlsx',
    '04_Analysis/SQL/results/company_trends.csv': 'company-trends.csv',
    '04_Analysis/SQL/results/headcount_sensitivity.csv': 'headcount-sensitivity.csv',
    '09_LinkedIn_Content/Post_01_AI_Savings/Ready_EN/Who_captures_the_value_of_AI.pdf': 'carousel.pdf',
    '09_LinkedIn_Content/Post_01_AI_Savings/Ready_ID/Siapa_yang_Menikmati_Penghematan_AI.pdf': 'carousel-id.pdf',
    '09_LinkedIn_Content/Post_02_TaskUs/Ready_EN/TaskUs_Revenue_per_Employee.pdf': 'taskus.pdf',
    '09_LinkedIn_Content/Post_02_TaskUs/Ready_ID/TaskUs_Pendapatan_per_Karyawan.pdf': 'taskus-id.pdf',
    '09_LinkedIn_Content/Post_03_AI_Adoption/Ready_EN/What_Counts_as_AI_Adoption.pdf': 'ai-adoption.pdf',
    '09_LinkedIn_Content/Post_03_AI_Adoption/Ready_ID/Kapan_AI_Disebut_Sudah_Digunakan.pdf': 'ai-adoption-id.pdf',
    '09_LinkedIn_Content/Post_04_Repeat_Calls/Ready_EN/Two_Calls_One_Parcel.pdf': 'repeat-calls.pdf',
    '09_LinkedIn_Content/Post_04_Repeat_Calls/Ready_ID/Dua_Telepon_Satu_Paket.pdf': 'repeat-calls-id.pdf',
    '09_LinkedIn_Content/Post_05_Indonesia_Pilot/Ready_EN/Two_Invoices_One_Payment.pdf': 'indonesia-pilot.pdf',
    '09_LinkedIn_Content/Post_05_Indonesia_Pilot/Ready_ID/Dua_Tagihan_Satu_Pembayaran.pdf': 'indonesia-pilot-id.pdf',
}
repo = 'https://github.com/ibra14-gif/bpo-ai-research/blob/main/'
out.mkdir(parents=True, exist_ok=True)
allowed = set(files.values()) | {'vercel.json', '.vercel', '.gitignore'}
for entry in out.iterdir():
    if entry.name not in allowed or entry.is_symlink():
        raise ValueError(f'Unexpected item in release folder: {entry.name}')


def link(match):
    original = match[2]
    url = urlsplit(original)
    if url.scheme:
        return match[0]
    path = url.path.removeprefix('../')
    if path in files:
        target = '/' + files[path].removesuffix('.html')
        if target == '/index':
            target = '/'
    elif path.endswith(('.ipynb', '.sql', '.md')) and (root / path).is_file():
        target = repo + path
    else:
        raise ValueError(original)
    return match[1] + '="' + target + ('#' + url.fragment if url.fragment else '') + '"'


for source, name in files.items():
    if not name.endswith('.html'):
        shutil.copyfile(root / source, out / name)
        continue
    html = (root / source).read_text(encoding='utf-8-sig')
    markup, separator, script = html.partition('<script>')
    html = re.sub(r'(href|src)="([^"]+)"', link, markup) + separator + script
    if 'muse.ai/s/' in html.lower():
        raise ValueError('Private link in web content')
    (out / name).write_text(html, encoding='utf8')

config = {
    'cleanUrls': True,
    'headers': [{'source': '/(.*)', 'headers': [
        {'key': 'X-Content-Type-Options', 'value': 'nosniff'},
        {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'},
    ]}],
}
(out / 'vercel.json').write_text(json.dumps(config, indent=2), encoding='utf8')
print(f'{len(files)} public files staged in {out.relative_to(root)}')

"""Export whole-rupiah negotiation thresholds from the saved Excel Summary."""
import csv
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree
from decimal import Decimal

here = Path(__file__).resolve().parent
with ZipFile(here.parent/'Excel/Contract_Model.xlsx') as book:
    summary = ElementTree.fromstring(book.read('xl/worksheets/sheet1.xml'))
cells = {c.get('r'): c.findtext('{*}v') for c in summary.findall('.//{*}c')}

def idr(cell):
    return int(Decimal(cells[cell]) * 1_000_000)

with (here/'pricing_thresholds.csv').open('w', newline='', encoding='utf8') as f:
    out = csv.writer(f, lineterminator='\n')
    out.writerow(['scenario','accepted_cases','delivery_cost_idr','staffing_invoice_idr',
                  'outcome_invoice_idr','outcome_minus_staffing_idr','outcome_minus_manual_idr',
                  'max_rate_below_staffing_idr','min_rate_match_staffing_contribution_idr',
                  'min_rate_break_even_idr','min_rate_preserve_manual_contribution_idr'])
    for col, name in zip('CDEF', ['Manual','Pilot','Rework','Scale']):
        n = int(cells[col+'7'])
        cost, staff, outcome = [idr(col+str(row)) for row in (8,9,10)]
        out.writerow([name,n,cost,staff,outcome,outcome-staff,outcome-idr('C9'),
                      (staff-1)//n, (staff+n-1)//n, (cost+n-1)//n,
                      (cost+idr('C12')+n-1)//n])

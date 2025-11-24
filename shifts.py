# shifts.py
# logika pro výběr směn z výprav
import re
import random
from typing import Optional


PROVOZ_PATTERN = r"^([A-Z]{2,4})\s+(\d{1,2}/\d{2})"




def detect_vehicle_row(ws, evc: str, start_row=4, evc_col=2, max_rows=400) -> Optional[int]:
if not evc:
return None
evc = str(evc).strip()
for r in range(start_row, start_row + max_rows):
cell = ws.cell(r, evc_col).value
if not cell:
continue
if evc in str(cell):
return r
return None




def find_day_column(ws, day_number: int, search_rows=(1,2,3,4,5)) -> Optional[int]:
for header_row in search_rows:
vals = ws.row_values(header_row)
for idx, v in enumerate(vals, start=1):
try:
if int(str(v).strip('. ')) == day_number:
return idx
except:
continue
return None




def pick_any_shift_from_provoz(ws, day_col: int, start_row=4, max_rows=400):
out = []
for r in range(start_row, start_row + max_rows):
v = ws.cell(r, day_col).value
if v and str(v).strip() and 'záloha' not in str(v).lower():
out.append(str(v).strip())
if not out:
return None
return random.choice(out)
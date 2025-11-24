# monthly_task.py
from sheets import open_sheet
from shifts import detect_vehicle_row, find_day_column, pick_any_shift_from_provoz
from utils import next_month_sheet_name_for, now_local

def run_monthly(spreadsheet_id: str, creds):
sh = open_sheet(spreadsheet_id, creds)
today = now_local()
target_name = next_month_sheet_name_for(today)
try:
monthly_ws = sh.worksheet(target_name)
except Exception as e:
print("Target monthly sheet not found:", target_name)
return


# iterate columns for days (scan header row to detect day columns)
# assume headers in row 1..5 contain day numbers
# find day columns in the sheet by scanning row1..5
day_cols = []
for c_idx in range(1, 60):
header_val = None
for r in range(1,6):
v = monthly_ws.cell(r, c_idx).value
if v and str(v).strip().isdigit():
header_val = int(str(v).strip())
break
if header_val:
day_cols.append((c_idx, header_val))
if not day_cols:
print("No day columns found")
return


# for each driver row
for r in range(3, 101):
name = monthly_ws.cell(r,1).value
if not name:
continue
vehicle = monthly_ws.cell(r,2).value
for c_idx, daynum in day_cols:
cell = monthly_ws.cell(r, c_idx).value
if not cell:
continue
val = str(cell).strip()
if val.upper() == 'Z' or val.upper() == 'V':
continue
# else: assume it's provoz code, try to replace
provoz_code = val
# find sheet for that provoz + month (e.g. BEN 01/26)
target_sheet_name = f"{provoz_code} {target_name.split(' ',1)[1]}"
try:
prov_ws = sh.worksheet(target_sheet_name)
except Exception:
# cannot find provoz sheet
continue
# find vehicle row
veh_num = None
if vehicle:
import re
m = re.search(r"(\d{3,4})", str(vehicle))
if m:
veh_num = m.group(1)
assigned = None
if veh_num:
row_veh = detect_vehicle_row(prov_ws, veh_num)
if row_veh:
day_col = find_day_column(prov_ws, daynum)
if day_col:
cell_v = prov_ws.cell(row_veh, day_col).value
if cell_v and 'záloha' not in str(cell_v).lower():
assigned = str(cell_v).strip()
if not assigned:
day_col = find_day_column(prov_ws, daynum)
if day_col:
assigned = pick_any_shift_from_provoz(prov_ws, day_col)
if assigned:
monthly_ws.update_cell(r, c_idx, assigned)
print('Monthly update finished')
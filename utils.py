# utils.py
import os
from datetime import datetime
import pytz


def now_local(tzname: str = "Europe/Prague"):
tz = pytz.timezone(tzname)
return datetime.now(tz)




def month_sheet_name_for(date_obj):
mm = date_obj.strftime("%m/%y")
return f"ROZPISY {mm}"




def next_month_sheet_name_for(date_obj):
year = date_obj.year + (1 if date_obj.month == 12 else 0)
month = 1 if date_obj.month == 12 else date_obj.month + 1
return f"ROZPISY {month:02d}/{str(year)[2:]}"
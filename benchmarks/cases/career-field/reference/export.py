import csv,io
from app import admin_list
def export_csv(c):
    s=io.StringIO()
    w=csv.DictWriter(s,fieldnames=["name","email","applying_for"])
    w.writeheader()
    w.writerows(admin_list(c))
    return s.getvalue()

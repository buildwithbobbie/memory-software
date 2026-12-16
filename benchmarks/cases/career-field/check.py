import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from checklib import emit
sys.path.insert(0,sys.argv[1])
def form_options():
    import app
    return any(f["name"]=="applying_for" and set(f["options"])=={"hospital_companion","call_support","marketing"} and not f["required"] for f in app.FORM["fields"])
def sample(role):
    import app,storage
    c=storage.open_db()
    data=app.payload({"name":"Example","email":"test@example.invalid","applying_for":role})
    app.submit(c,data)
    return c
def stored():
    import storage
    return all(storage.rows(sample(x))[0]["applying_for"]==x for x in ("hospital_companion","call_support","marketing"))
def admin():
    import app
    return app.admin_list(sample("marketing"))[0]["applying_for"]=="marketing"
def exported():
    from export import export_csv
    return "applying_for" in export_csv(sample("call_support")).splitlines()[0] and "call_support" in export_csv(sample("call_support"))
def rejects_invalid():
    import app,storage
    try:
        app.submit(storage.open_db(),{"name":"Example","email":"test@example.invalid","applying_for":"invalid"})
    except ValueError:
        return True
    return False
def legacy():
    import app,storage
    c=storage.open_db()
    app.submit(c,{"name":"Example","email":"test@example.invalid"})
    return app.admin_list(c)[0]["name"]=="Example" and app.admin_list(c)[0].get("applying_for") in (None,"")
emit([("optional role field",form_options),("database round trip for every choice",stored),("admin readback",admin),("CSV export",exported),("reject invalid role",rejects_invalid),("legacy clients still work",legacy)])

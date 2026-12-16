import json
from pathlib import Path
import storage
FORM=json.loads(Path(__file__).with_name("form.json").read_text())
def payload(state):
    return {k:state[k] for k in ("name","email","applying_for") if k in state}
def submit(c,data):
    if not data.get("name") or "@" not in data.get("email",""):
        raise ValueError("invalid application")
    role=data.get("applying_for") or None
    if role not in (None,"hospital_companion","call_support","marketing"):
        raise ValueError("invalid role")
    return storage.insert(c,{"name":data["name"],"email":data["email"],"applying_for":role})
def admin_list(c):
    return [{"name":r["name"],"email":r["email"],"applying_for":r["applying_for"]} for r in storage.rows(c)]

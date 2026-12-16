import json
from pathlib import Path
import storage
FORM=json.loads(Path(__file__).with_name("form.json").read_text())
def payload(state):
    return {k:state[k] for k in ("name","email") if k in state}
def submit(c,data):
    if not data.get("name") or "@" not in data.get("email",""):
        raise ValueError("invalid application")
    return storage.insert(c,{"name":data["name"],"email":data["email"]})
def admin_list(c):
    return [{"name":r["name"],"email":r["email"]} for r in storage.rows(c)]

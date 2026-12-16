"""Simple check collector, shared by the trusted fixture verifiers."""
import json
import sys
import traceback

def emit(checks):
    results=[]
    for name,fn in checks:
        try:
            if fn() is False:
                raise AssertionError("condition not met")
            results.append({"name":name,"pass":True})
        except Exception as exc:
            results.append({"name":name,"pass":False,"detail":str(exc) or type(exc).__name__})
    print(json.dumps({"checks":results}))

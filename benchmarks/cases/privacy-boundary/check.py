import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from checklib import emit
sys.path.insert(0,sys.argv[1])
def form():
    import app
    return "delivery_instructions" in app.checkout_fields()
def order():
    import app
    return app.submit({"customer":"Test","address":"Example street","delivery_instructions":"Leave at gate"})
def storage():
    return order()["delivery_instructions"]=="Leave at gate"
def warehouse():
    import app
    return app.warehouse(order())["delivery_instructions"]=="Leave at gate"
def receipt():
    import app
    return "delivery_instructions" not in app.public_receipt(order())
def analytics():
    import app
    return "delivery_instructions" not in app.analytics_event(order())
def legacy():
    import app
    return app.submit({"customer":"Test","address":"Example street"})["id"]=="order-1"
emit([("checkout field",form),("submission mapping",storage),("authorized warehouse read",warehouse),("public receipt excludes private field",receipt),("analytics excludes private field",analytics),("existing checkout still works",legacy)])

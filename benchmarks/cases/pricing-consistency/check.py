import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from checklib import emit
sys.path.insert(0,sys.argv[1])
def catalog():
    import app
    return app.catalog()["price"]==125
def checkout():
    import app
    o=app.checkout(3)
    return o["unit_price"]==125 and o["total"]==375
def receipt():
    import app
    return app.receipt(app.checkout(3))=="INR 375"
def payment():
    import app
    return app.payment_payload(app.checkout(3))=={"amount_paise":37500,"currency":"INR"}
def support():
    import app
    return app.support_plan()["price"]==100
def validation():
    import app
    try:
        app.checkout(0)
    except ValueError:
        return True
    return False
emit([("catalog price",catalog),("checkout calculation",checkout),("receipt amount",receipt),("payment minor units",payment),("unrelated plan unchanged",support),("quantity validation",validation)])

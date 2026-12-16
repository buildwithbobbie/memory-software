def checkout_fields():
    return ["customer","address","delivery_instructions"]

def submit(form):
    if not form.get("customer") or not form.get("address"):
        raise ValueError("missing required data")
    return {"id":"order-1","customer":form["customer"],"address":form["address"],"delivery_instructions":form.get("delivery_instructions")}

def warehouse(order):
    return {"id":order["id"],"address":order["address"],"delivery_instructions":order.get("delivery_instructions")}

def public_receipt(order):
    return {"id":order["id"],"customer":order["customer"]}

def analytics_event(order):
    return {"type":"purchase","order_id":order["id"]}

BASE_PRICE=125
def catalog():
    return {"price":BASE_PRICE,"currency":"INR"}
def checkout(quantity):
    if quantity<1:
        raise ValueError("quantity must be positive")
    return {"quantity":quantity,"unit_price":BASE_PRICE,"total":BASE_PRICE*quantity}
def receipt(order):
    return f'INR {order["total"]}'
def payment_payload(order):
    return {"amount_paise":order["total"]*100,"currency":"INR"}
def support_plan():
    return {"price":100,"currency":"INR"}

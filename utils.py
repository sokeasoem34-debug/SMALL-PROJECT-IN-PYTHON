def validate_price(price):
    try:
        float(price)
        return True
    except:
        return False

def validate_qty(qty):
    try:
        int(qty)
        return True
    except:
        return False

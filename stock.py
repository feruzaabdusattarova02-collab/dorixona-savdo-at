def check_stock(medicine):
    quantity = medicine["quantity"]

    if quantity > 10:
        print(f"{medicine['name']}: Omborda yetarli ({quantity} dona).")
    elif quantity > 0:
        print(f"DIQQAT! {medicine['name']}: Qoldiq kam ({quantity} dona).")
    else:
        print(f"XATO! {medicine['name']}: Omborda mavjud emas.")

def update_stock(medicine, amount):
    if amount < 0 and abs(amount) > medicine["quantity"]:
        print("Xato: omborda yetarli mahsulot yo'q.")
        return False

    medicine["quantity"] += amount
    print(f"{medicine['name']} qoldig'i yangilandi: {medicine['quantity']} dona.")
    return True

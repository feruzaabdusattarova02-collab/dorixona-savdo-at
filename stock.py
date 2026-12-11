def check_stock(medicine):
    if medicine["quantity"] > 0:
        print(f"{medicine['name']}: {medicine['quantity']} dona mavjud.")
    else:
        print(f"{medicine['name']}: omborda mavjud emas.")

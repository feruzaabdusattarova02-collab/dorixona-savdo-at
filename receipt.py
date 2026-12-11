def create_receipt(name, price, quantity):
    if price <= 0 or quantity <= 0:
        print("Xato: narx va miqdor musbat bo'lishi kerak.")
        return 0

    total = price * quantity

    print("\n========== DORIXONA SAVDO CHEKI ==========")
    print(f"Dori nomi: {name}")
    print(f"Narxi: {price} so'm")
    print(f"Miqdori: {quantity} dona")
    print(f"Jami: {total} so'm")
    print("==========================================")

    return total

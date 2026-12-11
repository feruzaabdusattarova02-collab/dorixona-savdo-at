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

def calculate_discount(total, discount_percent):
    if discount_percent < 0 or discount_percent > 100:
        print("Xato: chegirma 0 dan 100 foizgacha bo'lishi kerak.")
        return total

    discount = total * discount_percent / 100
    final_price = total - discount

    print(f"Chegirma: {discount_percent}%")
    print(f"Chegirma summasi: {discount:.2f} so'm")
    print(f"Yakuniy summa: {final_price:.2f} so'm")

    return final_price

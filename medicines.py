medicines = []

def add_medicine(name, price, quantity):
    if price <= 0 or quantity < 0:
        print("Xato: narx musbat, miqdor esa manfiy bo'lmasligi kerak.")
        return

    medicine = {
        "name": name,
        "price": price,
        "quantity": quantity
    }
    medicines.append(medicine)
    print(f"{name} dorisi ro'yxatga qo'shildi.")

def show_medicines():
    print("\n--- Dorilar ro'yxati ---")
    if not medicines:
        print("Hozircha dorilar mavjud emas.")
        return

    for medicine in medicines:
        print(
            f"{medicine['name']} | "
            f"{medicine['price']} so'm | "
            f"{medicine['quantity']} dona"
        )

def search_medicine(name):
    for medicine in medicines:
        if medicine["name"].lower() == name.lower():
            print(
                f"Topildi: {medicine['name']} | "
                f"{medicine['price']} so'm | "
                f"{medicine['quantity']} dona"
            )
            return medicine

    print(f"{name} nomli dori topilmadi.")
    return None

medicines = []

def add_medicine(name, price, quantity):
    medicine = {
        "name": name,
        "price": price,
        "quantity": quantity
    }
    medicines.append(medicine)
    print(f"{name} dorisi ro'yxatga qo'shildi.")

def show_medicines():
    print("\n--- Dorilar ro'yxati ---")
    for medicine in medicines:
        print(
            f"{medicine['name']} | "
            f"{medicine['price']} so'm | "
            f"{medicine['quantity']} dona"
        )

# main.py

from routes import ROUTES, TRAIN_TYPES, CLASSES
from fare import final_fare
from models import Passenger
from utils import safe_int_input, safe_float_input


def get_distance(src, dest):
    if (src, dest) in ROUTES:
        return ROUTES[(src, dest)]
    elif (dest, src) in ROUTES:
        return ROUTES[(dest, src)]
    else:
        return None


def apply_promo(total):
    code = input("Enter promo code (or press Enter): ").strip()

    if code == "ADG20":
        return total * 0.8
    elif code == "WINTER500":
        return max(0, total - 500)
    elif code == "":
        return total
    else:
        print(" Invalid promo code")
        return total


def main():
    print("🚆 Railway Booking System")

    src = input("Enter source: ")
    dest = input("Enter destination: ")

    distance = get_distance(src, dest)
    if not distance:
        print(" Route not found")
        return

    print("\nTrain Types:")
    for k, v in TRAIN_TYPES.items():
        print(k, v["name"])

    train_choice = safe_int_input("Choose train: ")
    train = TRAIN_TYPES.get(train_choice)

    print("\nClasses:")
    for k, v in CLASSES.items():
        print(k, v["name"])

    class_choice = safe_int_input("Choose class: ")
    travel_class = CLASSES.get(class_choice)

    num = safe_int_input("Number of passengers: ")

    passengers = []

    for i in range(num):
        print(f"\nPassenger {i+1}")
        name = input("Name: ")
        age = safe_int_input("Age: ")
        baggage = safe_float_input("Baggage (kg): ")

        p = Passenger(name, age, baggage)

        p.fare = final_fare(distance, age, train, travel_class, baggage)
        passengers.append(p)

    total = sum(p.fare for p in passengers)

    final_total = apply_promo(total)

    print("\n===== BILL =====")
    for p in passengers:
        print(f"{p.name}: ₹{p.fare}")

    print(f"\nSubtotal: ₹{total}")
    print(f"Final Total: ₹{round(final_total,2)}")


if __name__ == "__main__":
    main()
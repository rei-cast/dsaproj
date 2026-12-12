from stack import Stack

def run_garage():
    parking_garage = Stack(capacity=10)
    history = {}  # siya nag track ng plates arrival and departures overall
    history2 = {}

    print("== PUP PARKING GARAGE SYSTEM ==")

    while True:
        plate = input("\nEnter car plate number (or 'view' / 'exit'): ").strip().upper()

        if plate == 'EXIT':
            print("Exiting system...")
            break

        if plate == 'VIEW':
            print(f"\nCurrent Garage (Bottom -> Top): {parking_garage.display()}")
            print(f"Occupancy: {parking_garage.size()}/10")
            continue

        action = input("Enter action ('a' for arrival, 'd' for departure): ").strip().lower()

        if plate not in history:
            history[plate] = {'arrivals': 0, 'departures': 0}

        # this handles arrival
        if action == 'a':
            if parking_garage.is_full():
                print(f"Garage is full! Car {plate} cannot enter.")
            elif plate in parking_garage.display():
                print(f"Car {plate} is already inside.")
            else:
                parking_garage.push(plate)
                history[plate]['arrivals'] += 1
                print(f"Car {plate} parked successfully.")

        # this handles departure (STRICTLY top-only rule)
        elif action == 'd':
            if parking_garage.is_empty():
                print("Garage is empty.")
            elif parking_garage.peek() != plate:
                print(f"Car {plate} cannot depart because another car is blocking it.")
            else:
                departed_car = parking_garage.pop()
                history[departed_car]['departures'] += 1
                print(f"Car {departed_car} has departed.")

        else:
            print("Invalid action.")
            continue

        # Print state update
        print("-" * 35)
        print(f"Current Garage: {parking_garage.display()}")
        print(f"Stats for [{plate}]: {history[plate]['arrivals']} Arrival(s), {history[plate]['departures']} Departure(s)")
        print("-" * 35)

if __name__ == "__main__":
    run_garage()
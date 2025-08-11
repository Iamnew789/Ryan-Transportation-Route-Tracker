# Ryan Transportation Route Tracker

routes = []

while True:
    print("\nTransportation Route Tracker")
    print("1. Add Route")
    print("2. View Routes")
    print("3. Delete Route")
    print("4. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        origin = input("Enter origin: ")
        destination = input("Enter destination: ")
        eta = input("Enter estimated time (minutes): ")
        routes.append([origin, destination, eta])
        print("Route added!")

    elif choice == "2":
        if not routes:
            print("No routes yet.")
        else:
            for i, r in enumerate(routes, start=1):
                print(f"{i}. {r[0]} -> {r[1]} ({r[2]} mins)")

    elif choice == "3":
        num = int(input("Enter route number to delete: "))
        if 1 <= num <= len(routes):
            routes.pop(num - 1)
            print("Route deleted.")
        else:
            print("Invalid number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again.")
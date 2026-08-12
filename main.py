print("Welcome to Holiday Planner!")
print("1 - Beach Holiday")
print("2 - Mountain Holiday")

choice = int(input("Enter 1 or 2: "))

if choice == 1:
    print("1 - Swimming")
    print("2 - Sandcastle Building")

    beach_activity = int(input("Enter 1 or 2: "))

    if beach_activity == 1:
        print("You picked: Swimming")
        print("Best time: Morning")
        print("Carry sunscreen and water")
    else:
        print("You picked: Sandcastle Building")
        print("Best time: Evening")
        print("Carry a bucket and spade")

elif choice == 2:
    print("1 - Hiking")
    print("2 - Camping")

    mountain_activity = int(input("Enter 1 or 2: "))

    if mountain_activity == 1:
        print("You picked: Hiking")
        print("Best for: Exploring trails")
        print("Wear comfortable shoes")
    else:
        print("You picked: Camping")
        print("Best for: Staying close to nature")
        print("Carry a tent and flashlight")

else:
    print("That was not a valid choice.")

print("Your holiday plan is ready!")
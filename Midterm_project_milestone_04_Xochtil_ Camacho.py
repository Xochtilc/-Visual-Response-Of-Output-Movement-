# Xochtil Camacho-LED Project - Simple Loop
while True:
    print("\nPick one:")
    print("1. Blink")
    print("2. Chase")
    print("3. Fade")
    print("4. EV lights info")
    print("5. Exit")
    choice = input("Enter 1-5: ")
    if choice == "1":
        print("LEDs blink...")
    elif choice == "2":
        print("LEDs chase...")
    elif choice == "3":
        print("LEDs fade...")
    elif choice == "4":
        print("EVs use LEDs for brake, turn, and head lights.")
    elif choice == "5":
        print("Bye!")
        break
    else:
        print("Wrong, try again.")
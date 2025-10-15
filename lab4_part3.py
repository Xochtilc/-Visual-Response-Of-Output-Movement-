##################################
# Lab 04 Part 3 Template
# Course: EE021 - Fall 2025
# Name: Xochtil Camacho
##################################

##################################
### Task: Combine Level 1 and Level 2 together into a game.. ####
### Ask the user to choose a level by entering 1 or 2 ####
##################################
import random

# Importing the two levels directly here:
def level1():
    resistance = 120
    score = 0
    print("\nLevel 1: Resistor is 120 ohms.")

    while True:
        try:
            v = float(input("Voltage (V): "))
            i = float(input("Current (A): "))

            if i == 0:
                print("Current cannot be zero. Game over.")
                break

            r_calc = v / i

            if r_calc == resistance:
                score += 1
                print("Correct! Score:", score)
            else:
                print("Incorrect. R =", round(r_calc, 2), "Ω. Game over.")
                break

            cont = input("Continue? (yes/no): ").strip().lower()
            if cont == "no":
                break
        except ValueError:
            print("Invalid input. Game over.")
            break

    print("Final Score (Level 1):", score)


def level2():
    volts = 100
    score = 0
    print("\nLevel 2: Voltage is 100 V. R is between 95–105 Ω.")

    while True:
        R = int(random.uniform(95, 105))
        actual_i = volts / R
        attempts = 0
        win = False

        while attempts < 3:
            try:
                guess = float(input(f"Attempt {attempts+1}: Guess current (A): "))
                attempts += 1
                if 0.9 * actual_i <= guess <= 1.1 * actual_i:
                    print("Correct! I =", round(actual_i, 3))
                    score += 1
                    print("Score:", score)
                    win = True
                    break
                else:
                    print("Wrong guess.")
            except ValueError:
                print("Invalid input.")
                attempts += 1

        if not win:
            print("Out of attempts. I =", round(actual_i, 3))
            break

        cont = input("Continue? (yes/no): ").strip().lower()
        if cont == "no":
            break

    print("Final Score (Level 2):", score)


# Main Menu
print("Ohm’s Law Game")
while True:
    print("\n1 - Play Level 1")
    print("2 - Play Level 2")
    print("3 - Exit")
    choice = input("Enter 1, 2, or 3: ").strip()

    if choice == "1":
        level1()
    elif choice == "2":
        level2()
    elif choice == "3":
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice. Enter 1, 2, or 3.")

##################################
# Lab 04 Part 1
# Course: EE021 - Fall 2025
# Name: Xochtil Camacho
##################################

import random

##################################
# Level 1: Ohm’s Law Check
##################################
def level1():
    print("\n--- Level 1 ---")
    resistance = 120
    score = 0

    while True:
        try:
            v = float(input("Voltage (V): "))
            i = float(input("Current (A): "))

            if i == 0:
                print("No current allowed. Ending game.")
                break

            r_calc = v / i

            if r_calc == resistance:
                score += 1
                print("Good job! Score:", score)
            else:
                print("Nope. R =", round(r_calc, 2), "Ω. Game over.")
                break

            cont = input("Play again? (yes/no): ").strip().lower()
            if cont == "no":
                break

        except ValueError:
            print("Not a number. Game over.")
            break

    print("Level 1 score:", score)


##################################
# Lab 04 Part 2
# Course: EE021 - Fall 2025
# Name: Xochtil Camacho
##################################

##################################
# Level 2: Guess the Current
##################################
def level2():
    print("\n--- Level 2 ---")
    volts = 100
    score = 0
    print("V = 100 V")
    print("R is between 95–105 Ω")

    while True:
        R = int(random.uniform(95, 105))
        actual_i = volts / R
        tries = 0
        win = False

        while tries < 3:
            try:
                guess = float(input(f"Try {tries+1}: Guess I (A): "))
                tries += 1

                if 0.9 * actual_i <= guess <= 1.1 * actual_i:
                    print("Nice! I =", round(actual_i, 3))
                    score += 1
                    print("Score:", score)
                    win = True
                    break
                else:
                    print("Wrong guess.")

            except ValueError:
                print("Not valid.")
                tries += 1

        if not win:
            print("No more tries. I =", round(actual_i, 3))
            break

        cont = input("Play again? (yes/no): ").strip().lower()
        if cont == "no":
            break

    print("Level 2 score:", score)


##################################
# Lab 04 Part 3
# Course: EE021 - Fall 2025
# Name: Xochtil Camacho
##################################

##################################3
# Main Game Menu
##################################
def main_game():
    print("Ohm’s Law Game")
    while True:
        print("\n1 - Level 1")
        print("2 - Level 2")
        print("3 - Quit")
        choice = input("Choose 1, 2, or 3: ").strip()

        if choice == "1":
            level1()
        elif choice == "2":
            level2()
        elif choice == "3":
            print("Thanks for playing!")
            break
        else:
            print("Pick 1, 2, or 3.")


if __name__ == "__main__":
    main_game()

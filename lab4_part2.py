##################################
# Lab 04 Part 2 Template
# Course: EE021 - Fall 2025
# Name: Xochtil Camacho
##################################
import random

##################################
### Task 1.1: For random sampling and informing the range to the user. ####
##################################
volts = 100
score = 0
print("Level 2: Voltage is 100 V.")
print("The hidden resistance is between 95 and 105 ohms.")

while True:
    resistance_random = random.uniform(95, 105)
    chosen_resistance = int(resistance_random)
    actual_current = volts / chosen_resistance

    ##################################
    ### Task 1.2: The user has three attempts to guess the current within a 10% error margin. ####
    ##################################
    attempts = 0
    success = False

    while attempts < 3:
        try:
            guess = float(input(f"Attempt {attempts+1}: Guess the current (A): "))
            attempts += 1

            lower = 0.9 * actual_current
            upper = 1.1 * actual_current

            if lower <= guess <= upper:
                ##################################
                ### Task 1.3: If correct, add point and ask to continue. ####
                ##################################
                print("Correct! Actual current =", round(actual_current, 3))
                score += 1
                print("Score:", score)
                success = True
                break
            else:
                print("Wrong guess.")
        except ValueError:
            print("Invalid input.")
            attempts += 1

    if not success:
        print("Out of attempts. Actual current =", round(actual_current, 3))
        break

    cont = input("Do you want to continue? (yes/no): ").strip().lower()
    if cont == "no":
        break

print("Final Score:", score)

##################################
# Lab 04 Part 1 Template
# Course: EE021 - Fall 2025
# Name: Xochtil Camacho
##################################

##################################
### Task 1.1: Initialize the Game ####
##################################
resistance = 120
score = 0
print("Level 1: The resistor value is fixed at 120 ohms.")

##################################
### Task 1.2: Two separate input statements for voltage and current. ####
##################################
while True:
    try:
        voltage = float(input("Enter voltage (V): "))
        current = float(input("Enter current (A): "))

        ##################################
        ### Task 1.3: Calculate the resistance using Ohm's Law. ####
        ##################################
        if current == 0:
            print("Current cannot be zero. Game over.")
            break

        r_calc = voltage / current

        ##################################
        ### Task 1.4: Ask to continue or end the game, and give 1 point if correct. ####
        ##################################
        if r_calc == resistance:
            score += 1
            print("Correct! Score:", score)
        else:
            print("Incorrect. Resistance was", round(r_calc, 2), "Ω. Game over.")
            break

        ##################################
        ### Task 1.5: Continue or exit with 'no'. ####
        ##################################
        cont = input("Do you want to continue? (yes/no): ").strip().lower()
        if cont == "no":
            break

    except ValueError:
        print("Invalid input. Game over.")
        break

print("Final Score:", score)

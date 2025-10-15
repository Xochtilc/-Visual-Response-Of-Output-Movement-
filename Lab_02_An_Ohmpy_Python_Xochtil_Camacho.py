##################################
# Lab 02Lab Resistor Calculator 
# Name: Xochtil Camacho
##################################

##################################
### Task 1: Orient Resistor ####
##################################
print("Please hold the resistor so the tolerance band (gold or silver) is on the RIGHT side.")
print("This way, you will read the color bands from LEFT to RIGHT correctly.\n")

####################################
### Task 2: Input Color Bands ####
####################################
print('Please input the first (Left to Right) color by number.')
print('Please choose from: \n0. Black \n1. Brown \n2. Red \n3. Orange \n4. Yellow')
print('5. Green \n6. Blue \n7. Purple \n8. Gray \n9. White \n10. Gold \n11. Silver \n12. Pink')
first_color = input("Enter the number for the FIRST band: ")

print("\nNow enter the second band.")
second_color = input("Enter the number for the SECOND band: ")

print("\nNow enter the multiplier band.")
third_color = input("Enter the number for the MULTIPLIER band: ")

print("\nNow enter the tolerance band.")
fourth_color = input("Enter the number for the TOLERANCE band: ")

####################################
### Task 3: Calculate Resistance ###
####################################

# First digit
if first_color == "0":
    first_digit = 0
elif first_color == "1":
    first_digit = 1
elif first_color == "2":
    first_digit = 2
elif first_color == "3":
    first_digit = 3
elif first_color == "4":
    first_digit = 4
elif first_color == "5":
    first_digit = 5
elif first_color == "6":
    first_digit = 6
elif first_color == "7":
    first_digit = 7
elif first_color == "8":
    first_digit = 8
elif first_color == "9":
    first_digit = 9

# Second digit
if second_color == "0":
    second_digit = 0
elif second_color == "1":
    second_digit = 1
elif second_color == "2":
    second_digit = 2
elif second_color == "3":
    second_digit = 3
elif second_color == "4":
    second_digit = 4
elif second_color == "5":
    second_digit = 5
elif second_color == "6":
    second_digit = 6
elif second_color == "7":
    second_digit = 7
elif second_color == "8":
    second_digit = 8
elif second_color == "9":
    second_digit = 9

# Multiplier
if third_color == "0":
    multiplier = 1
elif third_color == "1":
    multiplier = 10
elif third_color == "2":
    multiplier = 100
elif third_color == "3":
    multiplier = 1000
elif third_color == "4":
    multiplier = 10000
elif third_color == "5":
    multiplier = 100000
elif third_color == "6":
    multiplier = 1000000
elif third_color == "7":
    multiplier = 10000000
elif third_color == "8":
    multiplier = 100000000
elif third_color == "9":
    multiplier = 1000000000
elif third_color == "10":
    multiplier = 0.1
elif third_color == "11":
    multiplier = 0.01

# Tolerance
if fourth_color == "10":
    tolerance = "±5%"
elif fourth_color == "11":
    tolerance = "±10%"
elif fourth_color == "1":
    tolerance = "±1%"
elif fourth_color == "2":
    tolerance = "±2%"
elif fourth_color == "8":
    tolerance = "±0.05%"
elif fourth_color == "9":
    tolerance = "±0.1%"
else:
    tolerance = "±20%"  # Default if no tolerance color

# Calculate resistance
resistance = (first_digit * 10 + second_digit) * multiplier

print("\nThe resistor value is:", resistance, "Ohms", tolerance)

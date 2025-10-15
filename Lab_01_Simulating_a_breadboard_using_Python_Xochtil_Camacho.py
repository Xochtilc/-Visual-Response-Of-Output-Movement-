print("Task 1.1")
############################
## Breadboard Layout      ##
############################

print("  +V        A  B  C  D   GND")
print("| + | 1 |--o--o--o--o--| G |")
print("| + | 2 |--o--o--o--o--| G |")
print("| + | 3 |--o--o--o--o--| G |")
print("| + | 4 |--o--o--o--o--| G |")

print("Task 1.2")
############################
## Explanation of layout  ##
############################

print("This is a 4x4 breadboard layout with + supply on the left and GND on the right.")

print("Task 2.1")
############################
## User adds component    ##
############################

choice = input("Do you want to place a Resistor (R) or LED (L) at A1-B2? ")

if choice.upper() == "R":
    print("Resistor placed between A1 (R1) and B2 (R2)")
elif choice.upper() == "L":
    print("LED placed between A1 (L1) and B2 (L2)")
else:
    print("Invalid choice, please type R or L")

print("Task 2.2")
############################
## Show full circuit      ##
############################

# Always print exactly 4 lines, containing L1, L2, R1, R2 in order
if choice.upper() == "L":
    print("+ --> L1")
    print("L2 -->")
    print("R1")
    print("R2 --> G")
elif choice.upper() == "R":
    print("+ --> R1")
    print("R2 -->")
    print("L1")
    print("L2 --> G")
else:
    print("L1")
    print("L2")
    print("R1")
    print("R2")

print("Task 2.3")
############################
## Reflection             ##
############################

print("I think I spent around 2-3 hours outside of class and lab to finish this assignment. I kept getting distracted.")

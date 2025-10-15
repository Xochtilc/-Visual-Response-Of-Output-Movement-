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

if choice == "R":
    print("Resistor placed between A1 (R1) and B2 (R2)")
elif choice == "L":
    print("LED placed between A1 (L1) and B2 (L2)")
else:
    print("Invalid choice, please type R or L")
print("Task 2.2")
############################
## Show full circuit      ##
############################
print("+ --> L1 --> L2 --> R1 --> R2 --> G")
print("Task 2.3")
############################
## Reflection             ##
############################

print("I think I spent around 2-3 hours outside of class and lab to finish this assignment I kept getting distracted.")

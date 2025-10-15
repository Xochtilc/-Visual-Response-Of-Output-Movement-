###################################################
# Lab 03 - EE 021
# Completed template with all tasks
# Do not remove the provided print statements.
###################################################

# ===================== Task 1 =====================
supply_voltage = 5.0
print("Task 1: Input Desired Voltage")
# Keep the below line exactly as is
desired_voltage = float(input("Enter desired voltage between 0 and 2.5 V: "))
# Do not change line below (autograder reads it)
print("\nTask 1: Desired voltage by the user is:", desired_voltage, "V")


# ===================== Task 2 =====================
print("\nTask 2: 100Ω Series Divider")

R1_value = 100   # fixed resistor value (Ω)
R_last = 100     # last resistor where Vout is measured (Ω)
n = 0            # number of R1 resistors
vout = 0

# Iteratively increase n until vout is close to desired voltage
while vout < desired_voltage:
    n += 1
    R_total = n * R1_value + R_last
    vout = supply_voltage * (R_last / R_total)

# Do not change these prints
print(f"Task 2: Total number of R1 resistors needed: {n}")
print(f"Task 2: Voltage across the last resistor: {vout:.2f} V")


# ===================== Task 3 =====================
print("\nTask 3: Fixed R_last to 3700Ω")
supply_voltage = 5.0
desired_voltage = float(input("Enter desired voltage between 0 and 2.5 V: "))

R1_value = 1000   # new series resistor value
R_last = 3700     # fixed last resistor
n = 0
vout = 0

while vout < desired_voltage:
    n += 1
    R_total = n * R1_value + R_last
    vout = supply_voltage * (R_last / R_total)

print(f"Task 3: Total number of R1 resistors needed: {n}")
print(f"Task 3: Voltage across the last resistor: {vout:.2f} V")


# ===================== Task 4 =====================
print("\nTask 4: Limit on number of resistors")
supply_voltage = 5.0
desired_voltage = float(input("Enter desired voltage between 0 and 2.5 V: "))

R1_value = 100   # back to 100 Ω
R_last = 100     # fixed last resistor
n = 0
vout = 0
MAX_RESISTORS = 10
limit_reached = False

while vout < desired_voltage:
    n += 1
    if n > MAX_RESISTORS:
        limit_reached = True
        print("Task 4 - limit reached")
        break
    R_total = n * R1_value + R_last
    vout = supply_voltage * (R_last / R_total)

print(f"Task 4: Total number of R1 resistors needed: {n}")
print(f"Task 4: Voltage across the last resistor: {vout:.2f} V")


# ===================== Task 5 =====================
print("\nTask 5: Iterate R1 value with fixed last resistor")
supply_voltage = 5.0
desired_voltage = float(input("Enter desired voltage between 0 and 2.5 V: "))

R_last = 1000    # fixed last resistor
R1_value = 1000  # starting value
increment = 10   # step size (Ω)
vout = 0

while vout < desired_voltage:
    R1_value += increment
    vout = supply_voltage * (R_last / (R1_value + R_last))

print(f"Resistor R1 Value Needed: {R1_value} Ω")
print(f"Output Voltage Achieved: {vout:.2f} V")

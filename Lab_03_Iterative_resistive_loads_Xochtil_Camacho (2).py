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
R_last = 100     # last resistor (Ω)
best_vout = 0
best_n = 0
n = 0

# Search for the best n
while True:
    n += 1
    R_total = n * R1_value + R_last
    vout = supply_voltage * (R_last / R_total)
    # update best if closer
    if abs(vout - desired_voltage) < abs(best_vout - desired_voltage):
        best_vout = vout
        best_n = n
    # break if vout goes below desired
    if vout <= desired_voltage:
        break

n = best_n
vout = best_vout
print(f"Task 2: Total number of R1 resistors needed: {n}")
print(f"Task 2: Voltage across the last resistor: {vout:.2f} V")


# ===================== Task 3 =====================
print("\nTask 3: Fixed R_last to 3700Ω")
supply_voltage = 5.0
desired_voltage = float(input("Enter desired voltage between 0 and 2.5 V: "))

R1_value = 1000
R_last = 3700
best_vout = 0
best_n = 0
n = 0

while True:
    n += 1
    R_total = n * R1_value + R_last
    vout = supply_voltage * (R_last / R_total)
    if abs(vout - desired_voltage) < abs(best_vout - desired_voltage):
        best_vout = vout
        best_n = n
    if vout <= desired_voltage:
        break

n = best_n
vout = best_vout
print(f"Task 3: Total number of R1 resistors needed: {n}")
print(f"Task 3: Voltage across the last resistor: {vout:.2f} V")


# ===================== Task 4 =====================
print("\nTask 4: Limit on number of resistors")
supply_voltage = 5.0
desired_voltage = float(input("Enter desired voltage between 0 and 2.5 V: "))

R1_value = 100
R_last = 100
MAX_RESISTORS = 10
best_vout = 0
best_n = 0
limit_reached = False

for n in range(1, MAX_RESISTORS + 1):
    R_total = n * R1_value + R_last
    vout = supply_voltage * (R_last / R_total)
    if abs(vout - desired_voltage) < abs(best_vout - desired_voltage):
        best_vout = vout
        best_n = n
    if vout <= desired_voltage:
        break
else:
    limit_reached = True
    print("Task 4 - limit reached")

n = best_n
vout = best_vout
print(f"Task 4: Total number of R1 resistors needed: {n}")
print(f"Task 4: Voltage across the last resistor: {vout:.2f} V")


# ===================== Task 5 =====================
print("\nTask 5: Iterate R1 value with fixed last resistor")
supply_voltage = 5.0
desired_voltage = float(input("Enter desired voltage between 0 and 2.5 V: "))

R_last = 1000
R1_value = 1000
increment = 10
best_vout = 0
best_R1 = R1_value

while True:
    vout = supply_voltage * (R_last / (R1_value + R_last))
    if abs(vout - desired_voltage) < abs(best_vout - desired_voltage):
        best_vout = vout
        best_R1 = R1_value
    if vout <= desired_voltage:
        break
    R1_value += increment

R1_value = best_R1
vout = best_vout
print(f"Resistor R1 Value Needed: {R1_value} Ω")
print(f"Output Voltage Achieved: {vout:.2f} V")

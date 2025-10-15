###################################################
# A template for Lab 03 in EE 021
# Do not remove the print statements.
# They will be used by the autograder.
# You are free to add print statements for debugging.
# Watch out for TODO comments.
###################################################
supply_voltage = 5.0
print("Task 1: Input Desired Voltage")
# Keep the below line exactly as is
desired_voltage = input("Enter desired voltage between 0 and 2.5 V: ")

# ===================== Task 1 =====================
# TODO: Complete Task 1:
# Do not change line below (autograder reads it)
# Validate and convert input to float (handles some edge cases)
try:
    desired_voltage = float(desired_voltage)
except Exception:
    print("\nTask 1: Desired voltage by the user is:", desired_voltage, "V")
    print("Error: Invalid numeric input. Please provide a number between 0 and 2.5 V.")
    raise SystemExit(1)

if not (0.0 <= desired_voltage <= 2.5):
    print("\nTask 1: Desired voltage by the user is:", desired_voltage, "V")
    print("Error: Desired voltage out of allowed range (0 to 2.5 V). Exiting.")
    raise SystemExit(1)

print("\nTask 1: Desired voltage by the user is:", desired_voltage, "V")

# ===================== Task 2 =====================
print("\nTask 2: 100Ω Series Divider")
# TODO: declare the following variables (refer to Figure in the assignment)
R1_value = 100.0     # base resistor value (Ω)
R_last = 100.0       # last resistor (Ω)
n = 0
vout = None

# Iterative search for integer n that makes vout (across R_last) as close as possible to desired_voltage
# Start with n=0 (no R1 resistors)
prev_n = 0
prev_vout = supply_voltage * R_last / (prev_n * R1_value + R_last)  # when prev_n=0 this is supply_voltage

# If desired_voltage is equal to prev_vout, that's our answer
if abs(prev_vout - desired_voltage) < 1e-12:
    n = prev_n
    vout = prev_vout
else:
    n = 0
    best_n = prev_n
    best_vout = prev_vout
    best_diff = abs(best_vout - desired_voltage)

    # iterate until we pass desired_voltage (vout decreases with n)
    while True:
        n += 1
        vout = supply_voltage * R_last / (n * R1_value + R_last)
        diff = abs(vout - desired_voltage)

        if diff < best_diff:
            best_diff = diff
            best_n = n
            best_vout = vout

        # stop when vout <= desired_voltage (we crossed it), then choose best of last two
        if vout <= desired_voltage:
            # decide between the current (vout) and previous (best_vout) which was closer
            n = best_n
            vout = best_vout
            break

# Do not change these labels (autograder reads them)
print(f"Task 2: Total number of R1 resistors needed: {n}")
print(f"Task 2: Voltage across the last resistor: {vout:.2f} V")

# ===================== Task 3 =====================
print("\nTask 3: Fixed R_last to 3700Ω")
supply_voltage = 5.0
# Keep the below line exactly as is
desired_voltage = input("Enter desired voltage between 0 and 2.5 V: ")

# Validate and convert
try:
    desired_voltage = float(desired_voltage)
except Exception:
    print("\nTask 3: Invalid numeric input. Please provide a number between 0 and 2.5 V.")
    raise SystemExit(1)

if not (0.0 <= desired_voltage <= 2.5):
    print("\nTask 3: Desired voltage out of allowed range (0 to 2.5 V). Exiting.")
    raise SystemExit(1)

# TODO: update code below accordingly.
R1_value = 1000.0    # now each series resistor is 1000 Ω
R_last = 3700.0      # fixed last resistor
n = 0
vout = None

# Use iterative approach similar to Task 2
prev_n = 0
prev_vout = supply_voltage * R_last / (prev_n * R1_value + R_last)

if abs(prev_vout - desired_voltage) < 1e-12:
    n = prev_n
    vout = prev_vout
else:
    best_n = prev_n
    best_vout = prev_vout
    best_diff = abs(best_vout - desired_voltage)
    n = 0
    while True:
        n += 1
        vout = supply_voltage * R_last / (n * R1_value + R_last)
        diff = abs(vout - desired_voltage)
        if diff < best_diff:
            best_diff = diff
            best_n = n
            best_vout = vout

        if vout <= desired_voltage:
            n = best_n
            vout = best_vout
            break

# Do not change these labels (autograder reads them)
print(f"Task 3: Total number of R1 resistors needed: {n}")
print(f"Task 3: Voltage across the last resistor: {vout:.2f} V")

# ===================== Task 4 =====================
print("\nTask 4: Limit on number of resistors")
supply_voltage = 5.0
# Keep the below line exactly as is
desired_voltage = input("Enter desired voltage between 0 and 2.5 V: ")

# Validate and convert
try:
    desired_voltage = float(desired_voltage)
except Exception:
    print("\nTask 4: Invalid numeric input. Please provide a number between 0 and 2.5 V.")
    raise SystemExit(1)

if not (0.0 <= desired_voltage <= 2.5):
    print("\nTask 4: Desired voltage out of allowed range (0 to 2.5 V). Exiting.")
    raise SystemExit(1)

# TODO: Update these as needed.
R1_value = 1000.0    # same as Task 3
R_last = 3700.0
n = None
vout = None
limit_reached = False  # you will set to True if you stop because of MAX_RESISTORS

# TODO: your solution for Task 4 goes below this line and above the prints that
# follow.
MAX_RESISTORS = 10

best_n = 0
best_vout = supply_voltage * R_last / (0 * R1_value + R_last)
best_diff = abs(best_vout - desired_voltage)
achieved = False

for i in range(0, MAX_RESISTORS + 1):
    current_vout = supply_voltage * R_last / (i * R1_value + R_last)
    current_diff = abs(current_vout - desired_voltage)

    if current_diff < best_diff:
        best_diff = current_diff
        best_vout = current_vout
        best_n = i

    # if we reached or fell below desired_voltage, we consider that we've "achieved" crossing
    if current_vout <= desired_voltage:
        n = best_n
        vout = best_vout
        achieved = True
        break

# if loop finished without achieving the desired crossing
if not achieved:
    # We are out of resistors (limit reached).
    limit_reached = True
    # According to instructions, use a break to exit the loop; here the for-loop naturally finished at the limit.
    # Choose the best found within the allowed resistors.
    n = best_n
    vout = best_vout
    # print the required line when limit is reached
    print("Task 4 - limit reached")

# Your code must print when the limit is reached:
###### ONLY PRINT THE FOLLOWING LINE IF THE LIMIT IS REACHED ####
# print("Task 4 - limit reached")
#################################################################
print(f"Task 4: Total number of R1 resistors needed: {n}")
print(f"Task 4: Voltage across the last resistor: {vout:.2f} V")

# ===================== Task 5 =====================
print("\nTask 5: Iterate R1 value with fixed last resistor")
supply_voltage = 5.0
# Keep the below line exactly as is
desired_voltage = input("Enter desired voltage between 0 and 2.5 V: ")

# Validate and convert
try:
    desired_voltage = float(desired_voltage)
except Exception:
    print("\nTask 5: Invalid numeric input. Please provide a number between 0 and 2.5 V.")
    raise SystemExit(1)

if not (0.0 <= desired_voltage <= 2.5):
    print("\nTask 5: Desired voltage out of allowed range (0 to 2.5 V). Exiting.")
    raise SystemExit(1)

# TODO: Update these.
R_last = 1000.0
R1_value = 1000.0  # base resistor value in Ω
vout = None

# TODO: Your solution for Task 5 goes below this and above the prints that follow.

# We'll increment R1_value until voltage across R_last is within tolerance of desired_voltage.
# Use a small tolerance to get a close result.
TOLERANCE = 0.01   # Volts
INCREMENT = 1.0    # Ohms increment for R1_value
MAX_R1 = 10_000_000  # safety cap to stop infinite search

# vout formula: vout = supply_voltage * R_last / (R1_value + R_last)
current_R1 = R1_value
current_vout = supply_voltage * R_last / (current_R1 + R_last)
iterations = 0
max_iterations = int((MAX_R1 - current_R1) / INCREMENT) + 1

# If starting value already good enough:
if abs(current_vout - desired_voltage) <= TOLERANCE:
    vout = current_vout
    R1_value = current_R1
else:
    found = False
    while iterations < max_iterations:
        iterations += 1
        current_R1 += INCREMENT
        current_vout = supply_voltage * R_last / (current_R1 + R_last)
        if abs(current_vout - desired_voltage) <= TOLERANCE:
            found = True
            R1_value = current_R1
            vout = current_vout
            break
        # If vout has dropped below desired and previous was closer, pick the better one
        if current_vout < desired_voltage:
            # compare this current_vout and previous_vout
            prev_vout = supply_voltage * R_last / (current_R1 - INCREMENT + R_last)
            if abs(prev_vout - desired_voltage) <= abs(current_vout - desired_voltage):
                R1_value = current_R1 - INCREMENT
                vout = prev_vout
            else:
                R1_value = current_R1
                vout = current_vout
            found = True
            break

    if not found:
        # if not found within the cap, take the best approximation we have:
        R1_value = current_R1
        vout = current_vout

print(f"Resistor R1 Value Needed: {R1_value} Ω")
print(f"Output Voltage Achieved: {vout:.2f} V")

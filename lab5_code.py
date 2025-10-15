# lab5_code.py
# Lab 05: Data Analysis with For Loops
# Name: Xochtil Camacho

import matplotlib.pyplot as plt

# open all the files
time_file = open("timepoints.txt", "r")
volt_file = open("voltages.txt", "r")
curr_file = open("currents.txt", "r")

# skip the header line in timepoints.txt
time_file.readline()
# Skip header lines in voltage and current files if they exist
volt_file.readline()  # Skip header in voltage file
curr_file.readline()  # Skip header in current file

# make an empty list for power values
power_values = []

# read all three files together line by line
for t, v, c in zip(time_file, volt_file, curr_file):
    time = float(t.strip())
    voltage = float(v.strip())
    current = float(c.strip())

    # power = voltage * current
    power = voltage * current
    power_values.append(power)

# find the biggest power
max_power = max(power_values)

# print result
print("The maximum power value is", max_power, "watts.")

# close files
time_file.close()
volt_file.close()
curr_file.close()

# now make the I-V graph
volt_file = open("voltages.txt", "r")
curr_file = open("currents.txt", "r")

# Skip header lines again when reopening the files
volt_file.readline()  # Skip header in voltage file
curr_file.readline()  # Skip header in current file

voltages = []
currents = []

for v in volt_file:
    voltages.append(float(v.strip()))

for c in curr_file:
    currents.append(float(c.strip()))

plt.scatter(voltages, currents)
plt.title("I-V Curve")
plt.xlabel("Voltage (V)")
plt.ylabel("Current (A)")
plt.grid(True)
plt.show()

volt_file.close()
curr_file.close()
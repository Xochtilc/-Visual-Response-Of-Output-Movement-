# Write your pseudo code for the lab assignment task 2 
# Task 2 is to find the number of 100 ohm resistors needed to reach the desired voltage

# Write your code for task 1 first: ask the user for an input voltage
#### I plan to use a loop code that will initially lead me to make a random choice for my LED to choose a person looping in a cirlce for a game like structure using the code learned in class \
ex.from TA slide shown (lab)  
count = 0

while True:
    print("count is", count)
    count = count + 1
    
    if count == 100:   # check inside loop
        break         # stop loop when count reaches 100

# What do you need to define as constant values before beginning? Different variables I would need to define variables for all constant values in the circuit, for example,...

#### The volt and the resistor value 

# What is the initial output voltage? (You may use the formula in the lab assignment.)

# Or simply think about this: if you have two resistors of equal value to start with, then the output voltage will be 2.5V. Why?

#### Since the output voltage in a voltage divider circuit is based on the ratio of the two resistors and is half of the input voltage when they are equal, the voltage is 2.5V. 

# Do you need to add more 100-ohm resistors?

#### By connecting more than 100-ohm resistors in parallel, the circuit's output voltage will rise and its overall resistance will drop.  Vout = Vin * (R2 / (R1 + R2)) is an indicator of this.

# What happens when you add one more 100 ohm resistor? What is the output value?

#### By connecting a second 100-ohm resistor in parallel, the output voltage will rise and the total resistance will drop. 

# Until when, would you keep adding more 100 ohm resistors?

#### Increasing output voltage and decreasing total resistance because it is essentially connecting additional 100-ohm resistors in parallel until a desired value or circuit capacity is reached. 

# What other code you might need?
#### Probably the output voltage; additional code might be needed to modify the resistor values or input voltage.

# Print out the final answers
####
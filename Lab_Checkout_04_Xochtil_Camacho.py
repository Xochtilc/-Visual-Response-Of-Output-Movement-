import random
value = random.uniform(0, 5)
resistance = int(value)
attempts = 0
print("Guess the resistance value (between 0 and 5):")
while True:
    guess = int(input("Enter your guess: "))
    attempts += 1
    
    if guess == resistance:
        print("Correct! The resistance was", resistance)
        print("Number of attempts:", attempts)
        break
    else:
        print("Wrong, try again.")


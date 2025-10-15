import matplotlib.pyplot as plt

print("LED Project - Milestone 5")

# Blink pattern
print("\nBlink Pattern:")
print("LEDs ON")
print("LEDs OFF")

# Fade pattern and graph
print("\nFade Pattern:")
brightness = [0, 5, 10, 15, 20, 25]
print("Brightness levels:", brightness)

plt.plot(brightness)
plt.title("LED Brightness vs Time")
plt.xlabel("Step")
plt.ylabel("Brightness (%)")
plt.show()

# EV lights info
print("\nElectric Vehicle Lights:")
print("EVs use LEDs for charging, braking, and turn signals.")

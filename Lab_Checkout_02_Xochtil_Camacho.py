print("Resistor colors: black, brown, red, orange, yellow, green, blue, violet, gray, white")
color1 = input("First color: ")
color2 = input("Second color: ")
color3 = input("Third color: ")
if color1 == "brown" and color2 == "blue" and color3 == "violet":
    print("1, 6, 10000000")
elif color1 != "brown":
    print("The first colors wrong try again (˙◠ ˙)")
elif color2 != "blue":
    print("The second colors wrong try again (˙◠ ˙)")
elif color3 != "violet":
    print("The third colors wrong try again (˙◠ ˙)")
else:
    print("Wrong colors try again (˙◠ ˙)")



number1 = 0
number2 = 0
print("  ")
print("            🎮🎮 WELCOME TO THE GLYPH CHECK GAME 🎮🎮")
print("  ")
variable = int(input(" how many times are you going to play this game  :"))


for i in range(variable):

    print("  ")
    number1 = int(input("    you number1 add  :  "))
    number2 = int(input("    you number2 add  :  "))


    if (number1 == number2):
        print("  ")
        print("Answer  :")
        print("Both number are equal")
        print("  ")
    elif(number1 < number2):
        print("  ")
        print(" Answer  :")
        print(f"( {number1} ) is large than ( {number2} )")
        print("  ")
    else:
        (number1 > number2)
        print("  ")
        print("Answer  :")
        print(f"( {number2} ) is smaller than ( {number1} )")
        print("  ")


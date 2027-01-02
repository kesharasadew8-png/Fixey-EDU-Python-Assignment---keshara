import time

number1 = 0
number2 = 0

print("  ")
print("                      🎮🎮 WELCOME TO THE GLYPH CHECK GAME🎮🎮")
print("  ")

print("Loading ......")
time.sleep(1)

print("  ")
value = int(input("how many times are you goin to play this game  :"))
print("  ")

for i in range (value):

    number1 = input("you number1 add :")
    number2 = input("you number2 add :")
    print("  ")
    
    if (number1 == number2):
        print("both number are epual")
        print("  ")

    elif(number1 < number2):
        print(f"{number1} is large than {number2}")
        print("  ")

    else :
        (number1 > number2)
        print(f"{number1} is small than {number2}")
        print("  ")

print("🎈🎈THANK YOU FOR PLAY THE GAME🎈🎈")
print("  ")
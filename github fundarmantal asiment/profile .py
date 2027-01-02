import time

time.sleep(1)
print(" ")
print("                    WELCOME TO ")
print("       ^_____^ KESHARA STUDENT PROFILE ^_____^" )
print(" ")
time.sleep(1)
print("please wait Loadin with my profle ...")
time.sleep(2)
print(" ")

print("  My Name : Keshara Sadew")
time.sleep(1)
print("  My Age : 14")
time.sleep(1)
print("  My Grade : 9")
time.sleep(1)
print("  My School : K/Bombuvala Sri Dharmaloka Mha Vidyalaya")
time.sleep(1)
print("  My Favourite Subject : Maths and Geogropy")
time.sleep(1)
print("  My Favourite Class : Python class and Maths Class")
print(" ")
time.sleep(2)
print("         THANK YOU WATCHING MY PROFILE")


import time

number1 = 0
number2 = 0

print("                       🎮🎮 WELCOME TO THE GLYPH CHECK GAME 🎮🎮")
print("  ")

print("   Loading ..... ")

time.sleep(2)

print("  ")
value = int(input("   how many times are you going to play this game   : "))
print("  ")

for i in range(value):

    number1 = input("   you number1 add :")
    number2 = input("   you number2 add :")
    print("  ")

    if(number1 == number2):
        print("Both number are equal")
        print("  ")
    
    elif(number1 < number2):
        print(f"{number1} is large than {number2}")
        print("  ")
    else :
        (number1 > number2)
        print(f"{number1}is smaller than{number2}")
        print("  ")
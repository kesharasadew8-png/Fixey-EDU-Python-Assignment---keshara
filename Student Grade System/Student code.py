
print("                    ======  STUDENT GRADE SYSTEM  ======")
print("   ")
print("                        Welcome to the Student Grade")

print("  ")

value = int(input("Enter Number of Student :"))


for i in range(1 , value + 1):

    Mark = int(input("1 Enter Mark  :"))
    print("  ")

    if(Mark < 0 or Mark > 100):
        print("   ❌ Invalid Marks ! Please Enter Mark Between 0 and 100")
        print("  ")
        exit()
    else :
        print("   ✔ There is no problem with the mark, so you can continue with this program.")
        print("  ")

    mark = int(input("    Re - Entr The Previously Entered Mark  :"))
    name = str(input("    Enter Student Name                     :"))
    old = str(input("    Enter student grade and class           :"))
    subject = str(input("    Enter Subject                       :"))
    print("  ")    

    if(mark == 100 or mark >= 75):
        print("  ")
        grade = "A"
        print("                  🔷Student Name  :",name)
        print("                  🔷Student Grade and class  :",old)
        print("                  🔷You subject",subject)
        print("                  🔷You Mark  :",mark)
        print("                  🔷grade  :",grade)
        print("  ")

    elif(mark >= 65):
        grade = "B"
        print("                  🔷Student Name  :",name)
        print("                  🔷Student Grade and class  :",old)
        print("                  🔷You subject",subject)
        print("                  🔷You Mark  :",mark)
        print("                  🔷grade  :",grade)


    elif(mark >= 55):
        grade = "C"
        print("                  🔷Student Name  :",name)
        print("                  🔷Student Grade and class  :",old)
        print("                  🔷You subject",subject)
        print("                  🔷You Mark  :",mark)
        print("                  🔷grade  :",grade)


    elif(mark >= 35):
        grade = "S"
        print("                  🔷Student Name  :",name)
        print("                  🔷Student Grade and class  :",old)
        print("                  🔷You subject",subject)
        print("                  🔷You Mark  :",mark)
        print("                  🔷grade  :",grade)  


    else:
        (mark < 35)
        grade  = "W"
        print("                  🔷Student Name  :",name)
        print("                  🔷Student Grade and class  :",old)
        print("                  🔷You subject",subject)
        print("                  🔷You Mark  :",mark)
        print("                  🔷grade  :",grade)

print("  ")


    

number = "3"

number = int(input("choose a number between 0 and 10: "))
if number > 3:
    print("Wrong, its bigger than the number I want ")
elif number < 3:
    print("Wrong, go higher than that")
else:
    print("That is the correct number")
    
print(number)
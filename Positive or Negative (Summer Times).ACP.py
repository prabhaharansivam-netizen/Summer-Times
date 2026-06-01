print("Enter a number to declare if the entered number is Positive, Negative or Zero")
number = int(input("Enter a number:"))
if (number > 0):
    print(number, "is a Positive Number!!")
elif (number < 0):
    print(number, "is a Negative Number!!")
else:
    print("The entered number is Zero")
try: 
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1/num2
    print("Result", result)

except ZeroDivisionError: 
    print("Division by zero error has occurred!!")

except ValueError: 
    print("Please enter a whole number")

except: 
    print("Wrong input") #It only occurs if we take input without the it()

else: 
    print("No exceptions")

finally: 
    print("This will run anyway")
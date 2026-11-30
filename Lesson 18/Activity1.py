try: 
    number = int(input("Enter a number: "))
    print(number)
except ValueError as e: 
    print("Error occured: ", e)
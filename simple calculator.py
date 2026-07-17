print("1 - Add")
print("2 - Subtract")
print("3 - Multiply")
print("4 - Divide")
option = int(input("Choose an operation: "))

# Check if the option is valid using commas in the list
if option in [1, 2, 3, 4]:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    
    # All elif/else statements align with the 'if' above
    if option == 1:
        result = num1 + num2
    elif option == 2:
        result = num1 - num2
    elif option == 3:
        result = num1 * num2
    elif option == 4:
        # Using standard division (/) or floor division (//) depending on your preference
        result = num1 // num2

    print("The result of the operation is {}".format(result))

else:
    print("Invalid operation entered")
# Calculator for two digits

print("1 for Addition")
print("2 for Subtraction")
print("3 for Multilication")
print("3 for Division")


choice = int(input("Enter the no as per you want to perform : "))

if(choice == 1):
    num1 = float(input("Your 1st no is : "))
    num2 = float(input("Your 2nd no is : "))
    Result = num1 + num2
    print("Result" , Result)

elif(choice == 2):        
    num1 = float(input("Your 1st no is : "))
    num2 = float(input("Your 2nd no is : "))
    Result = num1 - num2
    print("Result" , Result)

elif(choice == 3):        
    num1 = float(input("Your 1st no is : "))
    num2 = float(input("Your 2nd no is : "))

    if(num2 == 0):
        print("Result cannot be divisible by 0")
    else:
     Result = num1*num2
     print("Result" , Result)

elif(choice == 4):        
    num1 = float(input("Your 1st no is : "))
    num2 = float(input("Your 2nd no is : "))
    Result = num1/num2
    print("Result" , Result)

else:
    print("You entered wrong input")

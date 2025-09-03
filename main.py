num1=int(input("Enter first number: "))
num2=int(input("Enter the second number: "))

op=input("Enter s for sum, sub for subtraction, div for division, mul for multiplication: ")


while True:
    if op=='s':
        result=num1+num2
        print(result)
    elif op=='sub':
        result=num1-num2
        print(result)
    elif op=='div':
        result=num1/num2
        print(result)
    elif op=='mul':
        result=num1*num2
        print(result)
    else:
        print("Invalid input")
    con=input("Do you want to continue (y/n)")
    num1 = result
    num2 = int(input("enter another number: "))
    op = input("Enter s for sum, sub for subtraction, div for division, mul for multiplication: ")

    if con=='n':
        print("loop ended")
        break


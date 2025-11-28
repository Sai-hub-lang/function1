# Write a funcction to print the operation of the arithmetic operators(+,-,*,/,%,//) using two numbers. Take 2 numbers from user and pass them to the function

number1 = int(input("Enter the number1:"))

number2 = int(input("Enter the number2:"))



def arithmetic(number1,number2):

    print("For addition enter :",1)
    print("For substraction enter :",2)
    print("For multiplication enter :",3)
    print("For division enter :",4)
    print("For modulo enter :",5)
    print("For floor:",6)
    n = int(input("Choose number from 1 to 6 for operation"))

    match n:

        case 1:
            print(number1,"&",number2,"addition is =",number1+number2)
        case 2:
            print(number1,"&",number2,"substraction is =",number1-number2)
        case 3:
            print(number1,"&",number2,"multiplication is =",number1*number2)
        case 4:   
            print(number1,"&",number2,"division is =",number1/number2)
        case 5:
            print(number1,"&",number2,"Modulo is =",number1%number2)
        case 6:
            print(number1,"&",number2,"Floor is =",number1//number2)

arithmetic(number1, number2)




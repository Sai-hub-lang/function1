# Write a function to check the maximum number between two numbes Take 2 numbers from user and pass them to the function



num1 = int(input("Enter the number1: "))
num2 = int(input("Enter the number2: "))

def max(n1,n2):
           if(n1>n2):
                  print(n1,"is greater")
           else:
                print(n2,"is greater")

max(num1,num2)


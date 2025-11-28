# Write a function to check if a number is even or odd. Take a number from user and pass it to function.


number = int(input("Enter the number:"))

def even_odd(n):

    if(n%2==0):
        print(n,"is even")
    else:
        print(n,"is odd")


even_odd(number)

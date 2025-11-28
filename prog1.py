# Write a function that prints the table of a number. Take a number from the user and pass it to the function


number = int(input("Enter the number:"))


def table(n):

    for i in range(1,10+1):
        print(n*i)


table(number)


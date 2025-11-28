# Write a function to check whether the person is eligible for voting. Take an age from user and pass it to the function.

age = int(input("Enter the age:"))

def vote(age):

    if(age>=18):
        print(age,"age person is eligible for voting")
    else:
        print(age,"age person is not eligible for voting")

vote(age)

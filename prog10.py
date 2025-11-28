# Write a function that return the area of a circle. Take the radius of the circle from the user and pass it to the function. Print the radius and area also


user = int(input("Enter the number:"))
def circle(rad):

    c = 3.14*rad*rad

    return c

res = circle(user)

print(res)

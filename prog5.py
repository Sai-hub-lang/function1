''' Write a function to check whether the character is vowel or a consonant.
                             Take a character from user and pass it to the function. '''


c = input("Enter the character ")


def char(c):

    a = ['a','e','i','o','u','A','E','I','O','U']

    if (c in a):
        print(c,"this is vowel")
    else:
        print(c,"this is consonant")

char(c)

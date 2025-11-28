# Write a function using variable-length arguments(*rgs) to find the average of any number of values.




def fun(*args):

       a= len(*args)
       b= sum(*args)
       
       c = b/a

       return c
      


a=[10,20,30]

res = fun(a)
print(res)




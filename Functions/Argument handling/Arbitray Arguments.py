#Unpacking any amount of arguments
"""
*args --> creates a tuple w/ the name args
**kwargs --> creates a dictionary w/ the name kwargs
    keyword = key
    keyword value = value
"""

#*args --> takes any amount of positional arguments and puts them into a tuple which you can reference within the function body
def add(*args):
    sum = 0
    for nums in args:
        sum += nums
    return print("The sum of these numbers is:",sum)

#*kwards --> takes any amount of keyword arguments and puts them into a dictionary
def people(**kwargs):
    lst = []
    for key,value in kwargs.items():
        temp_str = key + " : " + value
        lst.append(temp_str)
    return print(lst)

#function calls
add(125123,2352352,5235255,2,23,32,12,32,1,0)
people(Amresh = "CE", Dean = 'Finance', Aaron = "QF", Julian = 'BT' )

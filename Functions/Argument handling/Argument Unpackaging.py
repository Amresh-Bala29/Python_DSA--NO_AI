# * operator for argument unpackaging

# * --> assingment
a,b = [1,2] #regular target can only contain a singular element
print(a,b)

a,b,*c,d,e = [1,2,3,4,5,6,7,8,9]
print(a,b,c,d,e)

# * --> function calls
nums = [1,2,3]
def add(a,b,c):
    return a+b+c

# print(add(*nums))

# ** operator --> specially for unpacking dictionaries (keys must match the paramter name)
def p(a,b,c):
    return print(a,b,c)

data = {"a":1, "b":2, "c":3}

p(**data)






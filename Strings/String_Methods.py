#String Methods


str = "hello my name is Bob!"
data = "1,2,3,4,5,6,7,8,9,10"
set1 = {"1","2","3","4","5"}
list2 = ["My.   ", "    name.  ", " is          ", "Hershey", "and ", "i am    ", "the", "  best!"]
list3 = []

"""
#chaning char case
print(str.capitalize())
print(str.swapcase())
"""

"""
#splitting strings
print(str.split())
print(data.split(","))
"""

"""
#joining strings --> method called on the seperator, not the iterable
print("-".join(set1))
"""

"""
#removing characters 
print(str.strip("Bob!"))

for word in list2:
    list3.append(word.strip(" ."))
print(list3)
print(" ".join(list3))
"""

"""
#finding substrings
print(str.find("hello"))
"""

"""
# f-strings --> String Interpolation
name = "Amresh"
age = 19
height = 6.5 #unit: ft.
iq = 132
print(f"My name is {name} and I am {age} years old. I am {height} feet tall and have an iq of {iq} points.")
"""




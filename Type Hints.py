# Type Hints 
num1: int = 100
students: dict[str:int] = {"Amresh": 101, "Maha": 102, "Matt":103}

#isinstance() method for checking obj data types (returns a boolean expression)

num1_type = isinstance(num1, (str,int)) # <-- checks to see if num1 is an instance of the string or int class 
print(num1_type) # <-- should print True
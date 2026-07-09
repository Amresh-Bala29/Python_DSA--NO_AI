# Pass, break, continue

lst: list = list(range(1,11))
print("Original list:",lst)
#pass --> allows the Python interpreter to parse empty code blocks
def monkey():
    pass

#continue --> exit out of current iteration and move to next one
lst2 = []
for element in lst:
    if element % 2 == 0:
        lst2.append(element)
    else:
        continue
else:
    print("List w/ only even numbers:",lst2)

#break --> immediately exits the enclosing loop
count: int = 0
lst3: list = []
for elements in lst:
    lst3.append(elements)
    count += 1
    if count >= 5:
        break
print("First 5 numbers of list:", lst3)




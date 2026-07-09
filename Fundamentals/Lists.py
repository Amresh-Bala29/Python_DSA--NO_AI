#Lists

#Basic list
list1 = [1,2,3,4,5]

#print(list1)

#iterate through list1 and square each number (naive way)
"""
for nums in list1:
    list1[nums-1] = list1[nums-1] ** 2

print(list1)
"""

"""
#iterate through list1 and square each number (list comprehension)
list2 = [n**2 for n in list1]
print(list2)
"""

# element multiplication
# [print(num,end = "") for num in list1 for c in range(5)]

"""
# adding elements to a list
nums: list = [2,3,4,5,6]
print("OG List: ", nums)
nums.append(7)
print("After append: ",nums)
nums.extend((8,9,10))
print("After extend: ", nums)
nums.insert(0,1)
nums.insert(0,0)
print("After insertion: ", nums)
nums.clear()
print("List after clear() applied:", nums) # <-- automatic seperator in the print statment (no need to incldue space in string literal)
"""

"""
# updating a list --> use indexing to avoid index shifting
fav_fruits = ["apple", "banana", "cherry", "date"]

# new fav fruit
fav_fruits.insert(0, "Mangoes")

# Better approach to updating
fav_fruits[0] = "Jack Fruit"
print(fav_fruits)
"""

"""
# Deleting elements of a list --> pop(), remove(), del
nums = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,100,200]

print("OG list:", nums)
nums.remove(1)
print("List with first 1 removed:", nums)
print("Removed element + New List:", list(str(nums.pop(0))),"+", nums)
del nums[0]
del nums[:6]
print("List w/ all single digits removed:",nums)
nums_wo_even = [e for e in nums if e%2!=0]
print("List wo/ Even #'s:",nums_wo_even)

#Side task #1
print("List of even #'s:",[e for e in nums if e%2 == 0])
print("List of odd #'s:",[e for e in nums if e%2 != 0])

#Side task #2
print("List of #'s not containing a 1:", end= " ")
print([e for e in nums if '1' not in str(e)])
"""

# Concatenating Lists

nums1 = [1,2,3]
nums2 = [4,5,6]
print(nums1 + nums2)





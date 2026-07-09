#Dictionaries

#Creating a dictionary
#Typical way
Book_Ratings: dict = {"Harry Potter":10, "Lorax":10, "Lord of the Rings":6, "The Maze Runner":8, "Scythe":10}
Students: dict = {"Amresh": "Computer Engineering", "Aaron": "Quantative Finance", "Dean": "Finance", "Julian": "BT"}
#Create a dictionary by calling the dict constructor
wacky_dict: dict = dict(name = "Hershey", age = 8, weight = 20, breed = "Cockapoo")

"""
def perfect_scores(dictionary: dict):
    perfect = []
    for key,value in dictionary.items():
        if value == 10:
            perfect.append(key)
    return perfect
"""

#Accessing data --> returns what value is being stored at that key (exaactly what is being stored there, same type as value)
amresh_major: str = Students["Amresh"]
aaron_major: str = Students.get("Aaron")

# Adding/Modifying key-value pairs
Students["Dean"] = "Finance"
Students["Jack"] = "Marketing"

"""
#Deleting items from a dictionary
del Students["Amresh"] #deltes the item (key and value pair) Amresh
bye_aaron = Students.pop("Aaron")
print(bye_aaron)
key, value = Students.popitem() #takes no arguments
print(f"Item being popped w/ .popitem() --> always last inserted: Key: {key}, Value: {value}")
print(f"Dictionary before .clear() applied:", Students)
Students.clear()
print(f"Dictionary after .clear() applied:", Students)
"""


"""
#Iterating through Dictionary

#simple for-loop
for i in Students:
    print(i)

#dictionary built-in iteration methods
names = list(Students.keys())
majors = list(Students.values())
people = list(Students.items())
print(names,majors,people, sep = "\n")

"""
#test cases





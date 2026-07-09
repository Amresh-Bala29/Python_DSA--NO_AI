# JSON files
import json 

"""
#json.load()
with open('jay.json', 'r') as f:
    file = json.load(f)
    print(file)
"""


#json.dump()
data = {
  "name": "Amresh",
  "age": 19,
  "major": "Computer Engineering",
  "skills": ["Python", "C++", "AI"],
  "is_student": True
}

with open('jay2.json', 'w') as f:
    json.dump(data,f)
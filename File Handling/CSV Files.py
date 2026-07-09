# Handling csv files
import csv

"""
# csv.reader()
with open('handle.csv') as csvfile:
    file = csv.reader(csvfile)
    for line in file:
        print(line)
"""

"""
baka = [1,2,3]
#csv.DictReader
with open('handle.csv') as f:
    file = csv.DictReader(f)
    print(file.fieldnames) # <-- headers auto consumed by DictReader
    print(next(file)) # <-- print first element
    #prints all elements
    for elements in file:
        print(elements)
"""

"""
#csv.writer()
header = ("country", "gdp_trillion_usd", "continent", "year")
rows = [
    ["United States", 26.9, "North America", 2024],
    ["China", 17.7, "Asia", 2024],
    ["Germany", 4.5, "Europe", 2024],
    ["India", 3.6, "Asia", 2024]
]
with open('writer.csv', 'w') as file:
    writer = csv.writer(file)
    writer.writerow(header) # takes in any iterable as argument
    writer.writerows(rows)
"""

# .DictWriter()
future_missions = missions = [
    {"Space Craft": "Aurora-7", 
        "agency": "ISRO",
        "destination": "Europa",
        "launch_year": 2028
    },
    { "Space Craft": "Helios-3",
        "agency": "NASA",
        "destination": "Mars",
        "launch_year": 2026
    },
    {"Space Craft": "Luna-X", 
        "agency": "ESA",
        "destination": "Moon",
        "launch_year": 2025
    }
]
names = ("Space Craft", "agency", "destination", "launch_year") #must match the dictionary keys exactly
with open('Missions.csv', 'w') as f:
    classified = csv.DictWriter(f, fieldnames = names)
    classified.writeheader()
    classified.writerows(future_missions)
import csv 
import json

"""
Hacking the Fender Project

This program reads a CSV file of compromised usernames and passwords,
extracts the affected usernames, and saves them to a text file.
It then sends a confirmation message using a JSON file and replaces
the original passwords file with a new file containing a hacker
signature.

The project demonstrates basic file I/O in Python, including
reading and writing CSV, TXT, and JSON files, as well as iterating
through file data and managing program state.
"""

#Part 1
compromised_users = []
with open ("passwords.csv", 'r') as password_file:
  password_row = []
  password_csv = csv.reader(password_file)
  next(password_csv)
  for row in password_csv:
    password_row.append(row)
    compromised_users.append(row[0])

with open('compromised_users.txt', 'w') as compromised_user_file:
  for users in compromised_users:
    compromised_user_file.write(users + "\n")

#Part 2
with open('boss_message.json', 'w') as boss_message:
  boss_message_dict = {"recipient": "The Boss" , 
                        "message": "Mission Success"}
  json.dump(boss_message_dict,boss_message)

# Part 3
with open("new_passwords.csv", 'w') as new_passwords_obj:
  slash_null_sig = """ _  _     ___   __  ____             
/ )( \   / __) /  \(_  _)            
) \/ (  ( (_ \(  O ) )(              
\____/   \___/ \__/ (__)             
 _  _   __    ___  __ _  ____  ____  
/ )( \ / _\  / __)(  / )(  __)(    \ 
) __ (/    \( (__  )  (  ) _)  ) D ( 
\_)(_/\_/\_/ \___)(__\_)(____)(____/ 
        ____  __     __   ____  _  _ 
 ___   / ___)(  )   / _\ / ___)/ )( \
(___)  \___ \/ (_/\/    \\___ \) __ (
       (____/\____/\_/\_/(____/\_)(_/
 __ _  _  _  __    __                
(  ( \/ )( \(  )  (  )               
/    /) \/ (/ (_/\/ (_/\             
\_)__)\____/\____/\____/
"""
  new_passwords_obj.write(slash_null_sig)
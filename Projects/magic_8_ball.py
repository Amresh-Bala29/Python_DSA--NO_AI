"""
Magic 8-Ball Project
Module 1: Control Flow, Variable Creation
"""

#Import Statements
import random
#Magic 8 ball Variables and Data Structures
name = "Amresh"
question = "Am I tall?"

response = {1: "Yes - definitely",
          2:"It is decidedly so",
          3:"Without a doubt",
          4:"Reply hazy, try again",
          5:"Ask again later",
          6:"Better not tell you now",
          7:"My sources say no",
          8:"Outlook not so good",
          9:"Very doubtful"}


#Generating a random number (RNG)
random_number = random.randint(1,9)
#Program logic
print(f"{name} asks: {question}")
print(f"Magic 8-Ball's answer: {response[random_number]}")

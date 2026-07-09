# String practice
fav_word = "Hershey"
print(fav_word[:-1])

"""
#Slicing Python

print("First three letters of my favorite dog ever: " + fav_word[:3])
print("Full Word: " + fav_word[:])
print("Reverse Word: " + fav_word[::-1])
print("Every Second Character: " + fav_word[::2])

#Escape Character + String Interpolation 
print(f"And then {fav_word} said \"bark\"")
print(f"The dog was named, {fav_word}.")

"""
#membership testing function --> checking for a letter (case-insensitive)
def letter_check(word: str, letter: str):
    contains: bool = False
    for char in word.lower():
        if char == letter.lower():
            contains = True
    return contains

#Test cases
#print(letter_check(fav_word,"H"))
#print(len(fav_word))
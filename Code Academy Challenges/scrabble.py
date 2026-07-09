"""
Scrabble Scoring Project

This program simulates scoring in a game of Scrabble using Python dictionaries.
Letters are mapped to point values, words are scored by summing letter values,
and each player’s total score is calculated from the words they have played.

The project demonstrates:
- Using dictionaries to map keys to values
- List and dictionary comprehensions
- Iteration and accumulation patterns
- Functions for updating and maintaining shared state

Extensions include support for lowercase letters and dynamically updating player scores as new words are played.
"""


letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
lower_letters = [l.lower() for l in letters]
points = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 4, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10]

letter_to_points = {key:value for key,value in zip(letters, points)}
letter_to_points[" "] = 0

#letter_to_points adding lowercase letters
low_letter_points = {key:value for key,value in zip(lower_letters,points)}
letter_to_points.update(low_letter_points)


#score function w/ try/except block!!!
def score_word(word: str):
  point_total = 0
  for letter in word:
    try:
      point_total += letter_to_points[letter]
    except KeyError:
      continue
  return point_total

#testing out function
brownie_points = score_word("BROWNIE")
print(brownie_points)

#Score the Game
player_to_words = {'player1': ['BLUE','TENNIS','EXIT'],'wordNerd': ['EARTH','EYES','MACHINE'],'Lexi Con':['ERASER','BELLY','HUSKY'],'Prof Reader':['ZAP','COMA','PERIOD']}

player_to_points = {}

for player,words in player_to_words.items():
  player_points = 0
  for word in words:
    player_points += score_word(word)
  player_to_points[player] = player_points


print(player_to_points)

#additional functions --> more practice

def play_word(player: str, new_word: str = " "):
  player_to_words[player].append(new_word)
  update_point_totals(player, new_word)

def update_point_totals(player: str, word_played: str = " "):
  player_to_points[player] = player_to_points[player]+ score_word(word_played) 
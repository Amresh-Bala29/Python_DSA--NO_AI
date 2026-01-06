# Baseball Game Class

class Game:
    def __init__(self):
        self.team1 = []
        self.team2 = []
        self.players = Players.players
        self.coaches= Coaches.coaches
        #team assingment logic
        self.participants = Players.players + Coaches.coaches
        t1 = self.participants[0].team_name
        for person in self.participants:
            if person.team_name == t1:
                self.team1.append(person)
            else:
                self.team2.append(person)
    def display(self):
        print(f"Team 1: {self.team1}\nTeam 2: {self.team2}")

    def inning_passed(self):
        for obj in self.participants:
            obj.stamina -= 10

class Players:
    players = []
    def __init__(self, name, position, team_name,stamina = 100):
        self.name = name
        self.position = position
        self.team_name = team_name
        self.stamina = stamina
        Players.players.append(self)

    def __repr__(self):
        return f"name: {self.name}, position: {self.position}, Team Name: {self.team_name}"

    def trade(self, new_team: str):
        self.team_name = new_team
        return self.team_name
    
    def argue(self):
        print("That was a terrible call!!!")

class Coaches:
    coaches = []

    def __init__(self, name, team_name, stamina = 100, happy: int = 100):
        self.name = name
        self.team_name = team_name
        self.happy = happy
        self.stamina = stamina
        Coaches.coaches.append(self)

    def __repr__(self):
        return f"name: {self.name}, Team Name: {self.team_name}, Happy Level: {self.happy}"

    def grumpy(self):
        self.happy -= 10

    def yap(self,p):
        if type(p) == Players:
            print(f"{p}, lock in!")

# Test objects
p1 = Players("Amresh", "1B + P", "Colonials")
p2 = Players("Arion", "3B", "Colonials")
p3 = Players("Matt", "SS", "Colonials")
p4 = Players("Joey", "P + CF", "Performance")
p5 = Players("Ewan", "1B", "Performance")
p6 = Players("Drew", "C", "Performance")
c1 = Coaches("Patrick Stanley", "Colonials")
c2 = Coaches("Evans", "Performance", happy = 10)
game = Game()
game.display()
# Minion class idea

class Minion:
    
    # class variables
    names = [] # <-- list of names of minions
    instances = [] # <-- list of all minion objects 

    def __init__(self,name,eye_count, energy = 100, master = "Gru"): #default constructor
        self.name = name # attributes
        self.eye_count = eye_count
        self.energy = energy
        self.master = master
        Minion.names.append(self.name)
        Minion.instances.append(self)

    #Methods
    def bounds(self):
        if self.energy < 0:
            self.energy = 0
        if self.energy > 100:
            self.energy = 100

    def speak(self):
        print(f"{self.name} is speaking.")

    def work(self):
        self.energy -= 10
        self.bounds()
    
    def eat(self):
        self.energy += 10
        self.bounds()
    
    def describe(self):
        print(f"{self.name} has {self.eye_count} eyes, \
              an energy level of {self.energy}, and its master's name is {self.master}. \
                And he says, \"there will be another Despicable Me movie\"")
        
    def state(self):
        return [self.name, self.eye_count, self.energy, self.master]

# creating + testing object
bob = Minion("Bob", 2)
kevin = Minion("Kevin", 2)
stuart = Minion("Stuart", 1)

bob.speak()
print(bob.name)

"""
print(f"The three main minions are {bob.name}, {kevin.name}, and {stuart.name}.")
print(kevin.energy)
for a in range(1,10):
    kevin.work()
print(kevin.energy)
print(Minion.names)
print([num.eye_count for num in Minion.instances])
print([objs.state() for objs in Minion.instances])
"""

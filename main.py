import random
import csv
import math

'''
This is a fencing tournament simulator

A fencing tournament works like this:
- Each fencer has a name, age group (will remove for simplicity), rating and a discipline (we will stick to foil to keep it simple)
- A fencing tournament goes like this: pool rounds (4 pools for 16 people) -> direct elimination based on ranking -> first place winner (1st and 2nd fight it out), third place winner (3rd and 4th fight it out)
- There will be 16 people each tournament for the sake of consistency

'''
ratings = ["A", "B", "C", "D", "E", "U"]
groups  = ["Y8", "Y10", "Y12", "Y14", "Cadet", "Junior", "Senior", "Veteran"]

# to make names
adjectives = ["Meaty", "Marvelous", "Wimpy", "Beginner", "Novice", "Average Joe", "Magnificent", "Grand", "Stinky", "Elitist"]
names = []

with open("first-name-database.csv", mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter=";")

    data_list = []

    for row in reader:
        data_list.append(row)

for i in range(len(data_list)):
    names.append(data_list[i]["Name"])


class Fencer:
    def __init__(self, name, rating="", group="Senior"):
        self.name = name
        self.rating = rating
        self.group = group
        #self.pool_points = 0
        #self.pool_points_recv = 0
        self.pool_wins = 0
        self.pool_losses = 0
        self.de_wins = 0
        self.seeds_dict = {}


class Pool:
    def __init__(self, num):
        self.num = num
        self.fencers = []
        for _ in range(num):
            name = self.gen_name()
            rating = ratings[random.randint(0, len(ratings) - 1)]
            self.fencers.append(Fencer(name, rating))

        self.sim()

    def gen_name(self):
        return adjectives[random.randint(0, len(adjectives)) - 1] + " " + names[random.randint(0, len(data_list) - 1)]

    def sim(self):
        seeds = []
        for i in range(self.num):
            wins = random.randint(0, self.num - 1)
            self.fencers[i].pool_wins = wins
            self.fencers[i].pool_losses = self.num - wins

            '''if wins > math.ceil((self.num - 1) / 2):
                self.fencers[i].pool_points = random.randint(math.ceil((self.num - 1) / 2))
                self.fencers[i].pool_points_recv = (self.num - 1) - self.fencers[i].pool_points'''

        '''seeds = sorted(self.fencers, key=lambda s:s.pool_wins, reverse=True)
        
        counter = 0
        for i in seeds:
            counter += 1
            self.seeds_dict.update({counter: i})'''


class DirectElimination:
    def __init__(self, pools, num):
        self.num = num
        self.seeds_dict = {}
        self.fencers = []
        for pool in pools:
            #self.seeds_dict.update(pool.seeds_dict)
            for fencer in pool.fencers:
                self.fencers.append(fencer)
        
        self.fencers = sorted(self.fencers, key=lambda s: s.pool_wins, reverse=True)

        counter = 0
        for i in self.fencers:
            counter += 1
            self.seeds_dict.update({counter: i})

        print("Current Rankings and Seeding (1 is best, biggest number is worst): ")
        for seed, fencer in self.seeds_dict.items():
            print(f"{seed}. {fencer.name}")

        #print(self.seeds_dict)

        #self.seeds_dict = dict(sorted(self.seeds_dict.items(), key=lambda s:))

    def sim(self):
        while len(self.seeds_dict) > 1:
            #for num, fencer in self.seeds_dict.items():
            fencer1 = list(self.seeds_dict.items())[-1][1]  #self.seeds_dict.popitem() # weaker fencer
            fencer2 = list(self.seeds_dict.items())[0][1] #self.seeds_dict.pop(next(iter(self.seeds_dict))) # better fencer

            if fencer2.pool_wins >= 2 * fencer1.pool_wins:
                probability_win = random.randint(98, 100) # chance that fencer 2 will win
            elif fencer2.pool_wins >= math.ceil(1.5 * fencer1.pool_wins):
                probability_win = random.randint(95, 100)
            elif fencer2.pool_wins >= math.ceil(1.25 * fencer1.pool_wins):
                probability_win = random.randint(92, 100)
            else:
                probability_win = random.randint(85, 100)

            if probability_win == 100:
                print(f"{fencer2.name} is victorious and {fencer1.name} is eliminated! 15 to {str(random.randint(0, 14))}")
                self.seeds_dict.pop(list(self.seeds_dict.items())[-1][0])
            else:
                print(f"{fencer1.name} is victorious and {fencer2.name} is surprisingly eliminated! 15 to {str(random.randint(5, 14))}")
                self.seeds_dict.pop(list(self.seeds_dict.items())[0][0])

        print(f"The winner is: {list(self.seeds_dict.items())[0][1].name}!")

class Tournament:
    def __init__(self):
        print("Welcome to the Grand Fencing Tournament!")
        pools = [Pool(4), Pool(4), Pool(4), Pool(4)]

        for i in range(len(pools)):
            print(f"Pool {i}:")
            for fencer in pools[i].fencers:
                print(f"{fencer.name} has {fencer.pool_wins} wins and {fencer.pool_losses} losses")

        de = DirectElimination(pools, 16)
        de.sim()

tournament = Tournament()
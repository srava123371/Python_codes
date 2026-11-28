class basicplayer:
    def __init__(self,username):
        self.username=username
    def walk(self):
        print(f"{self.username} swings")
class warrior(basicplayer):
    def attack(self):
        print(f"{self.username} a heavy")
class paladin(warrior):
    def heal(self):
        print(f"{self.username} uses divine")
hero=paladin("suresh_hero")
hero.walk()
hero.attack()
hero.heal()


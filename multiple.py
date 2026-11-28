class basicplayer:
    def walk(self):
        print("swings")
class warrior:
    def attack(self):
        print("won")
class paladin(basicplayer,warrior):
    def heal(self):
        print("uses divine")
hero.walk()
hero.attack()
hero.heal()


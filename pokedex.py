class Pokemon:
    def __init__(self, entry, name, types, description, is_caught):
        self.entry = entry
        self.name = name
        self.types = types
        self.description = description
        self.is_caught = is_caught

    def speak(self):
        print(f"{self.name}, {self.name}!")

    def display_details(self, entry, name, types, description, is_caught):
        print(f"{self.entry}")
        print(f"{self.name}")
        print(f"{self.types}")
        print(f"{self.description}")
        print(f"{self.is_caught}")


pikachu = Pokemon(25, "Pikachu", [
                  "Electric"], "When several of these Pokémon gather, their electricity could build and cause lightning storms.", True)

charmander = Pokemon(4, "Charmander", [
                     "Fire"], "It has a preference for hot things. When it rains, steam is said to spout from the tip of its tail.", False)

bulbasaur = Pokemon(1, "Bulbasaur", [
                    "Grass", "Poison"], "A strange seed was planted on its back at birth. The plant sprouts and grows with this Pokémon.", True)

pikachu.speak()
charmander.speak()
bulbasaur.speak()

pikachu.display_details(25, "Pikachu", [
                        "Electric"], "When several of these Pokémon gather, their electricity could build and cause lightning storms.", True)
charmander.display_details(4, "Charmander", [
                           "Fire"], "It has a preference for hot things. When it rains, steam is said to spout from the tip of its tail.", False)
bulbasaur.display_details(1, "Bulbasaur", [
    "Grass", "Poison"], "A strange seed was planted on its back at birth. The plant sprouts and grows with this Pokémon.", True)

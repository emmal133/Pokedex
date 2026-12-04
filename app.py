import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
""" language=input("What language do you want it in? (english, japanese, chinese, french)") """

# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.

# Add a language choice feature and print the pokemons name based on the user input
""" for pokemon in data:
    if language=="english":
        print(pokemon["name"]["english"])
    if language=="japanese":
        print(pokemon["name"]["japanese"])
    if language=="chinese":
        print(pokemon["name"]["chinese"])
    if language=="french":
        print(pokemon["name"][ "french"]) """
# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user
type=input("What type of pokemon?(Grass, Poison, Fire, Flying, Water, Bug, Normal, Electric, Ground, Fighting, Psychic, Rock, Steel, Ice, Ghost, Fairy, Dragon, Dark):")
for pokemon in data:
    pokemon=[]
    pokemon.append
    if type.title() in pokemon["type"]:
        print(pokemon["name"])
    else:
        print("This type doesn't exist")
#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 
question=input("What name will you input to see what pokemons you get?")

#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!
poke=open("./moves.json",encoding="utf8")
info=json.load(poke)
def move():
    moves=input("What pokemon's moves do you want to see?")
    for pokemon in info:
        if poke in info:
            if poke['type'] in pokemon["type"]:
                print(moves["ename"])
        break
move()
import random as rand

#define a structure for a character

NAME = "name"
CURRENT_INIT = "current_init"
INIT_BONUS = "init_bonus"
INITIATIVE_TURN_THRESHOLD = 20
DEBUG = False

class character:
    def __init__(self, name, init_bonus, reflex):
        self.name = name
        self.init_bonus = init_bonus
        self.reflex = reflex
        self.current_init = reflex
        
    def to_string(self):
        return "Character: " + self.name + ", INIT: " + str(self.current_init) + ", BONUS: " + str(self.init_bonus) + ", REF: " + str(self.reflex)

# Array to hold all the characters in the encounter
initiative_order = []

def handle_round():
    
    for i in range(0, len(initiative_order)):
        chr = initiative_order[i]
        name = chr.name
        current_init = chr.current_init
        init_bonus = chr.init_bonus
        
        initiative_roll = rand.randint(1, 6) + rand.randint(1, 6) + rand.randint(1, 6)
        
        #debug
        if DEBUG: print(chr.to_string() + ", 3d6: " + str(initiative_roll))
        
        initiative_order[i].current_init += initiative_roll + init_bonus
    
    initiative_order.sort(key=lambda x: x.current_init, reverse=True)
    
    # While initiative is above INITIATIVE_TURN_THRESHOLD, sort the initiative, subtract INITIATIVE_TURN_THRESHOLD from the initiative, and repeat. These are the characters who get to act.
    while initiative_order[0].current_init >= INITIATIVE_TURN_THRESHOLD:
        chr = initiative_order[0]
        print(str(chr.current_init - INITIATIVE_TURN_THRESHOLD) + " - " + chr.name)
        initiative_order[0].current_init -= INITIATIVE_TURN_THRESHOLD
        initiative_order.sort(key=lambda x: x.current_init, reverse=True)

if __name__ == "__main__":

    #Open the "Characters.txt" file and read the characters into the initiative_order array
    with open("Characters.txt", "r") as f:
        for line in f:
            name, init_bonus, reflex = line.strip().split(",")
            added_character = character(name, int(init_bonus), int(reflex))
            initiative_order.append(added_character)
            #debug
            if DEBUG: print(added_character.to_string())
            
    #take input until the user types "exit"
    round = 0
    print("While in the encounter, type 'c' to continue to the next round, or 'x' to exit")
    while True:
        usr_input = input()
        
        if usr_input == "x":
            break
        elif usr_input == "c":
            round += 1
            print("Round " + str(round))
            handle_round()
        else:
            print("Invalid input")
            
    #create a GUI for the initiative tracker using tkinter
    
    
            
    
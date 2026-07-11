import random as rand

#define a structure for a character

NAME = "name"
CURRENT_INIT = "current_init"
INIT_BONUS = "speed"
INITIATIVE_TURN_THRESHOLD = 20
DEBUG = False

class character:
    def __init__(self, name:str, speed:int, reflex:int, move:int):
        self.name = str(name)
        self.reflex = int(reflex)
        self.speed = int(speed)
        self.move = int(move)
        
        self.current_init = self.reflex
        
    def to_string(self):
        return "Character: " + self.name + ", INIT: " + str(self.current_init) + ", REF: " + str(self.reflex) + ", SPD: " + str(self.speed) + ", MOVE: " + str(self.move)
    
    def to_string_short(self):
        return str(self.current_init) + " - " + str(self.name) + " | MOVE - " + str(self.move) + " (" + str(float(self.move) / 2) + " inches)"

# Array to hold all the characters in the encounter
initiative_order = []

def handle_round():
    
    for i in range(0, len(initiative_order)):
        chr = initiative_order[i]
        name = chr.name
        current_init = chr.current_init
        speed = chr.speed
        
        initiative_roll:int = rand.randint(1, 6) + rand.randint(1, 6) + rand.randint(1, 6)
        
        #debug
        if DEBUG: print(chr.to_string() + ", 3d6: " + str(initiative_roll))
        
        initiative_order[i].current_init += initiative_roll + speed
    
    initiative_order.sort(key=lambda x: x.current_init, reverse=True)
    
    # While initiative is above INITIATIVE_TURN_THRESHOLD, sort the initiative, subtract INITIATIVE_TURN_THRESHOLD from the initiative, and repeat. These are the characters who get to act.
    while initiative_order[0].current_init >= INITIATIVE_TURN_THRESHOLD:
        initiative_order[0].current_init -= INITIATIVE_TURN_THRESHOLD
        chr = initiative_order[0]
        print(str(chr.to_string_short())) 
        
        initiative_order.sort(key=lambda x: x.current_init, reverse=True)

if __name__ == "__main__":

    #Open the "Characters.csv" file and read the characters into the initiative_order array
    with open("Characters.csv", "r") as f:
        next(f) # skip the header line
        for line in f:
            name, speed, reflex, move = line.strip().split(",")
            added_character = character(name, speed, reflex, move)
            initiative_order.append(added_character)
            #debug
            if DEBUG: print(added_character.to_string())
            
    #take input until the user types "exit"
    round = 0
    print("Commands: c - next round, x - exit, add <name> <speed> <reflex> <move> - add character, rm <name> - remove character", "debug - toggle debug mode")
    while True:
        usr_input = input()
        
        #switch on user input
        
        command, args = usr_input.split(" ")[0], usr_input.split(" ")[1:]
        
        match command:
           
            case "c":
                round += 1
                print("Round " + str(round))
                handle_round()
            
            case "x":
                break
            
            case "add":
                #check the length and data type of the args
                try:
                    if len(args) != 4:
                        raise ValueError("Invalid number of arguments for 'add' command")
                    name = args[0]
                    speed = int(args[1])
                    reflex = int(args[2])
                    move = int(args[3])
                    added_character = character(name, speed, reflex, move)
                    initiative_order.append(added_character)
                    print("Added character: " + added_character.to_string())
                except ValueError as e:
                    print(e)
            
            case "rm":
                #check the length and data type of the args
                try:
                    if len(args) != 1:
                        raise ValueError("Invalid number of arguments for 'rm' command")
                    name = args[0]
                    removed_character = None
                    for chr in initiative_order:
                        if chr.name == name:
                            removed_character = chr
                            break
                    if removed_character is None:
                        raise ValueError("Character not found: " + name)
                    initiative_order.remove(removed_character)
                    print("Removed character: " + removed_character.to_string())
                except ValueError as e:
                    print(e)
            
            case "debug":
                DEBUG = not DEBUG
                print("Debug mode: " + str(DEBUG))
            
            case _:
                print("Invalid input")
            
    #create a GUI for the initiative tracker using tkinter
    
    
            
    
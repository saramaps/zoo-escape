# -*- coding: utf-8 -*-
"""
Text Adventure Game
An adventure in making adventure games.

To test your current solution, run the `test_my_solution.py` file.

Refer to the instructions on Canvas for more information.

"I have neither given nor received help on this assignment."
author: Sara Hensley
"""
__version__ = 8

# 2) print_introduction: Print a friendly welcome message for your game

def print_introduction():
    print ("~~~~~~~~~~~~~~~WELCOME TO THE ZOO~~~~~~~~~~~~~~~")
    print("- You are an animal locked up at the zoo.")
    print("- Choose your route wisely,")
    print("- and maybe you will escape.")
    print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


# 3) get_initial_state: Create the starting player state dictionary
    
def get_initial_state():
	initial_state = {"game status":"playing",
                 "location":"The Zoo",
                 "holding":"no item",
                 "character":"animal"} 
	return initial_state

# 4) print_current_state: Print some text describing the current game world

def print_current_state(initial_state):
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~"+initial_state["character"].upper()+"~~~~~~~~~~~~~~~~~~~~~~")  
    print("- Status:",initial_state["game status"])
    print("- Location:",initial_state["location"])
    print("- Holding:",initial_state["holding"])
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")    


# 5) get_options: Return a list of commands available to the player right now

def get_options(initial_state):
    #option sets:
    #start_options = "tiger","penguin","panda"
    #options1 = "pick up cheeto","pick up bobby pin","eat cheeto","insert bobby pin"
    #options2 = "go to gift shop","go to putt-putt course","go to orangutan exhibit"
    #options3 = "greet orangutan","laugh at orangutan","back to zoo grounds"
    #options4 = "back to zoo grounds","take a stuffie","admire statue" 
    #options5 = "play putt-putt","drive golf cart","back to zoo grounds"  
    #options6 = "go to parking lot","go to zoo gates"
    #options7 = "venture into lot","search trash bin","back to forked path"
    #options8 = "back to forked path","throw item at zookeeper","throw item in bushes","run past"
    #end_options = "escape to woods" 
    
    option_list = []
    
	#start_options
    if initial_state["location"]=="The Zoo":
        option_list.append("tiger")
        option_list.append("penguin")
        option_list.append("panda")
        option_list.append("quit")
        return option_list
    
	#options1 (Zoo Cage)
    elif initial_state["location"]=="Zoo Cage":
        if initial_state["holding"] == "bobby pin":
            option_list.append("insert bobby pin")
            option_list.append("pick up cheeto")
            option_list.append("pick up bobby pin")
            option_list.append("quit")
            return option_list 
        elif initial_state["holding"] == "cheeto":
            option_list.append("eat cheeto")
            option_list.append("pick up cheeto")
            option_list.append("pick up bobby pin")
            option_list.append("quit")
            return option_list
        else:
            option_list.append("pick up cheeto")
            option_list.append("pick up bobby pin")
            option_list.append("quit")
            return option_list
     
	#options2 (Zoo Grounds)   
    elif initial_state["location"]=="Zoo Grounds":
        if initial_state["holding"] == "map":
            option_list.append("go to orangutan exhibit")
            option_list.append("go to gift shop")
            option_list.append("go to putt-putt course")
            option_list.append("quit")
            return option_list
        else:
            option_list.append("go to orangutan exhibit")
            option_list.append("go to gift shop")
            option_list.append("quit")
            return option_list
        
	#options3 (Orangutan Exhibit)     
    elif initial_state["location"]=="Orangutan Exhibit": 
        option_list.append("greet orangutan")
        option_list.append("laugh at orangutan")
        option_list.append("back to zoo grounds")
        option_list.append("quit")
        return option_list  
       
    elif initial_state["location"]=="Orangutan Exhibit ": 
        if initial_state["holding"] == "monkey stuffie":
            option_list.append("give stuffie")
            option_list.append("greet orangutan")
            option_list.append("laugh at orangutan")
            option_list.append("back to zoo grounds")
            option_list.append("quit")
            return option_list
        else:
            option_list.append("greet orangutan")
            option_list.append("laugh at orangutan")
            option_list.append("back to zoo grounds")
            option_list.append("quit")
            return option_list  
        
	#options4 (Gift Shop)        
    elif initial_state["location"]=="Gift Shop":
        option_list.append("take a stuffie")
        option_list.append("admire statue")
        option_list.append("back to zoo grounds")
        option_list.append("quit")
        return option_list 

	#options5 (Putt-Putt Course)
    elif initial_state["location"]=="Putt-Putt Course":
        option_list.append("play putt-putt")
        option_list.append("drive golf cart")
        option_list.append("quit")
        return option_list
    
	#options6 (Forked Path)
    elif initial_state["location"]=="Forked Path":
        option_list.append("go to parking lot")
        option_list.append("go to zoo gates")
        option_list.append("quit")
        return option_list
    
	#options7 (Parking Lot)   
    elif initial_state["location"]=="Parking Lot":
        option_list.append("venture into lot")
        option_list.append("search trash bin")
        option_list.append("back to forked path")
        option_list.append("quit")
        return option_list
    
	#options8  (Zoo Gates)
    elif initial_state["location"]=="Zoo Gates":
        if initial_state["holding"] == "monkey stuffie":
            option_list.append("throw stuffie at zookeeper")
            option_list.append("throw stuffie in bushes")
            option_list.append("back to forked path")
            option_list.append("quit")
            return option_list
        elif initial_state["holding"] == "soda can":
            option_list.append("throw can at zookeeper")
            option_list.append("throw can on ground")
            option_list.append("back to forked path")
            option_list.append("quit")
            return option_list
        else:
            option_list.append("run past")
            option_list.append("back to forked path")
            option_list.append("quit")
            return option_list

	#end_options 
    elif initial_state["location"]=="Zoo Gates ":
        option_list.append("escape to woods")
        option_list.append("quit")
        return option_list                           
                           

# 6) print_options: Print out the list of commands available    

def print_options(option_list):
	for item in option_list:
		print("*",item)

# 7) get_user_input: Repeatedly prompt the user to choose a valid command
   
def get_user_input(option_list):
    user_input = input ("> ") 
    while user_input:
            return user_input
        
# 8) process_command: Change the player state dictionary based on the command

def process_command(user_input, initial_state):
    
    #QUIT
    if user_input == 'quit':
        initial_state["game status"] = 'quit'
           
    #Changes Character    
    #Changes Location to Zoo Cage    
    elif user_input == 'tiger':
        initial_state["location"] = "Zoo Cage"
        initial_state["character"] = "Tiger"
        print("")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("Tiger: RAWR...Good choice!")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    elif user_input == 'penguin':
        initial_state["location"] = "Zoo Cage"
        initial_state["character"] = "Penguin"
        print("")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Penguin: *waddle waddle* Let's do this!")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    elif user_input == 'panda':
        initial_state["location"] = "Zoo Cage"
        initial_state["character"] = "Panda"
        print("")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Panda: Be careful! I'm almost extinct!")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
        
    #Gives item (bobby pin)
    elif user_input == 'pick up bobby pin':
        initial_state["holding"] = "bobby pin"
        print ("")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"]+" looks at the lock...")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #Gives item (cheeto)
    elif user_input == 'pick up cheeto':
        initial_state["holding"] = "cheeto"
        print ("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"]+" seems hungry...")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #LOSE
    elif user_input == 'eat cheeto':
        print ("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Uh oh,",initial_state["character"]+" chokes on the cheeto...")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["game status"] = "lose"
    
    #Changes Location to Zoo Grounds
    #Uses item (bobby pin)
    elif user_input == 'insert bobby pin':
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"inserts the bobby pin into the lock,")
        print ("and the cage door creaks as it opens...")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["location"] = "Zoo Grounds"
        initial_state["holding"] = "no item"


    #Changes Location to Zoo Grounds
    elif user_input == 'back to zoo grounds':
        initial_state["location"] = "Zoo Grounds"
        if initial_state["holding"] == "map" :
            print("")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print (initial_state["character"],"gazes at the map.")
            print ("The map reveals another path...")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #Changes Location to Orangutan Exhibit      
    elif user_input == 'go to orangutan exhibit':
        initial_state["location"] = "Orangutan Exhibit"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"heads to orangutan exhibit.")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #Changes Location to Gift Shop     
    elif user_input == 'go to gift shop':
        initial_state["location"] = "Gift Shop"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"heads to the gift shop.")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

    #LOSE        
    elif user_input == 'admire statue':
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Accidentally,",initial_state["character"],"knocks over")
        print("the dolphin statue and gets crushed by it...")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["game status"] = "lose"   
    
    #Gives item (stuffie)  
    elif user_input == 'take a stuffie':
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("The stuffie is a monkey, how cute!")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["holding"] = "monkey stuffie"
 
    #Trades items (stuffie -> map)        
    elif user_input == 'give stuffie':
        initial_state["location"] = "Orangutan Exhibit"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Orangutan exchanges a map for the stuffie.")
        print ("Woah,",initial_state["character"],"has the Zoo Map!")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["holding"] = "map"
    
    elif user_input == 'view map':
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Zoo Grounds -> Putt-Putt Course -> Forked Path ")
        print ("Parking Lot -> Zoo Gates -> EXIT ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #Checks for specific item (stuffie)
    elif user_input == 'greet orangutan':
        initial_state["location"] = "Orangutan Exhibit "
        if initial_state["holding"] == "monkey stuffie" :
            print("")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print ("Wise Orangutan: I've always wanted a stuffie...")
            print ("*sniffle sniffle*")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        elif initial_state["holding"] != "monkey stuffie":
            print("")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print ("Wise Orangutan: Go away",initial_state["character"]+"!")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #LOSE     
    elif user_input == 'laugh at orangutan':
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Orangutan drops a banana peel on the ground.")
        print(initial_state["character"],"trips into the honey badger pitt!")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["game status"] = "lose"
    
    #Changes Location to Putt-Putt Course         
    elif user_input == 'go to putt-putt course':
        initial_state["location"] = "Putt-Putt Course"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"makes way to the putt-putt course.")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #LOSE  
    elif user_input == 'play putt-putt':
        initial_state["game status"] = "lose"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Clumsy",initial_state["character"],"readies the golf club,")
        print("but loses balance and falls into the alligator pond... ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #Changes Location to Forked Path  
    elif user_input == 'drive golf cart':
        initial_state["location"] = "Forked Path"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"]," drives through the course.")
        print ("A forked path diverges ahead...")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

    elif user_input == 'back to forked path':
        initial_state["location"] = "Forked Path"

    #Changes Location to Parking Lot   
    elif user_input == 'go to parking lot':
        initial_state["location"] = "Parking Lot"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"reaches the lot.")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #Gives item (soda can)
    elif user_input == 'search trash bin':
        initial_state["holding"] = "soda can"
    
    #LOSE   
    elif user_input == 'venture into lot':
        initial_state["game status"] = "lose"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("A minivan speeds through the lot hitting",initial_state["character"]+"!")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    #Changes Location to Zoo Gates
    elif user_input == 'go to zoo gates':
        initial_state["location"] = "Zoo Gates"
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"arrives at the gates.")
        print ("The Zookeeper paces back and forth at the exit.")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
    #LOSE
    elif user_input == 'run past':
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"tries to run past the Zookeeper!")
        print ("But the Zookeeper fires his net gun and arrests",initial_state["character"]+"...")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["game status"] = "lose"

    elif user_input == 'throw can at zookeeper':
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"throws soda can at Zookeeper!")
        print ("The enraged Zookeeper looks directly at",initial_state["character"]+",")
        print ("and shoots twenty tranquilizer darts!")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["game status"] = "lose"
            
    elif user_input == 'throw stuffie at zookeeper':
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"throws stuffie at Zookeeper!")
        print ("The Zookeeper seizes cute stuffie from",initial_state["character"]+".")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["game status"] = "lose" 
    
    
    elif user_input == 'throw stuffie in bushes':
        print("")                
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print (initial_state["character"],"throws the stuffie,")
        print ("but the Zookeeper does not notice...")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["holding"] = "no item"    
 
    # WIN    
    elif user_input == 'throw can on ground': 
        print("")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("The aluminum can rattles as it hits the ground,")
        print ("and the Zookeeper runs off to investigate the sound.")
        print("In the meantime,",initial_state["character"],"sneaks away...")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        initial_state["location"] = "Zoo Gates "  
        initial_state["holding"] = "no item"
            
    elif user_input == 'escape to woods':
        initial_state["game status"] = 'win'
		

# 9) print_game_ending: Print a victory, lose, or quit message at the end    

def print_game_ending(initial_state):   
    print("")
    if initial_state["game status"] == 'quit':
        print("Goodbye!")
    elif initial_state["game status"] == 'win':
        print("YOU ESCAPED THE ZOO! CONGRATS!")
    elif initial_state["game status"] == 'lose':
        print("ON NO YOU DIED!")  

      
# Command Paths to give to the unit tester
WIN_PATH = ["escape to woods"]
LOSE_PATH = ["eat cheeto","admire statue", "laugh at orangutan", "play putt-putt", "venture into lot", "throw can at zookeeper", "run past"]

# 1) Main function that runs your game, read it over and understand
# how the player state flows between functions.
def main():
    # Print an introduction to the game
    print_introduction()
    # Make initial state
    the_player = get_initial_state()
    # Check victory or defeat
    while the_player['game status'] == 'playing':
        # Give current state
        print_current_state(the_player)
        # Get options
        available_options = get_options(the_player)
        # Give next options
        print_options(available_options)
        # Get Valid User Input
        chosen_command = get_user_input(available_options)
        # Process Commands and change state
        process_command(chosen_command, the_player)
    # Give user message
    print_game_ending(the_player)

# Executes the main function
if __name__ == "__main__":
    '''
    You might comment out the main function and call each function
    one at a time below to try them out yourself '''
    main()
    ## e.g., comment out main() and uncomment the line(s) below
    # print_introduction()
    # print(get_initial_state())
    # ...
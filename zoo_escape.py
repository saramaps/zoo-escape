# -*- coding: utf-8 -*-
"""
Zoo Escape - Text Adventure Game

How to run it:
  - Run the file and type "play" to play the game, or "test" to run the tests.
  - From a terminal you can also skip the question:
        python zoo_escape.py play
        python zoo_escape.py test

"I have neither given nor received help on this assignment."
author: Sara Hensley
"""

###########################################################################
#                                THE GAME                                 #
###########################################################################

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
    user_input = input("> ").lower().strip()
    # Keep asking until the player types one of the listed options or 'quit'
    while user_input not in option_list and user_input != "quit":
        print("Sorry, that's not an option. Try again.")
        user_input = input("> ").lower().strip()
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
# WIN_PATH follows the blue boxes on the Zoo Escape diagram:
# cage -> zoo grounds -> gift shop -> orangutan -> putt-putt -> forked path
# -> parking lot (soda can) -> zoo gates -> woods
WIN_PATH = ["tiger",
            "pick up bobby pin", "insert bobby pin",
            "go to gift shop", "take a stuffie", "back to zoo grounds",
            "go to orangutan exhibit", "greet orangutan", "give stuffie",
            "back to zoo grounds", "go to putt-putt course", "drive golf cart",
            "go to parking lot", "search trash bin", "back to forked path",
            "go to zoo gates", "throw can on ground", "escape to woods"]
# LOSE_PATH follows one red box: the animal chokes on the cheeto
LOSE_PATH = ["tiger", "pick up cheeto", "eat cheeto"]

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


###########################################################################
#                               THE TESTER                                #
#        (from test_my_solution.py, @author: acbart, version 8)           #
###########################################################################
import unittest
from unittest.mock import patch
import sys
import os
import io
import re
import textwrap
import traceback
import contextlib
import pprint
import copy
import random

random.seed(0)

TOLERANCE = 3
THIS_FILE = globals().get('__file__', 'zoo_escape.py')
STUDENT_FILENAME = "zoo_escape.py"
FINAL_MODE = False

# The game functions live in this same file, so the tester uses this module
# instead of importing adventure.py.
# (Looking names up in globals() also works on web sandboxes that don't
# register the script as a normal module.)
class _ThisFile:
    def __getattr__(self, name):
        try:
            return globals()[name]
        except KeyError:
            raise AttributeError(name)
student_main = _ThisFile()

# Make sure we are using the right Python version.
PYTHON_3 = (sys.version_info >= (3, 0))
if not PYTHON_3:
    raise Exception("This code is expected to be run in Python 3.x")
    
def make_inputs(*input_list):
    '''
    Helper function for creating mock user input.
    
    Params:
        input_list (list of str): The list of inputs to be returned
    Returns:
        function (str=>str): The mock input function that is returned, which
                             will return the next element of input_list each
                             time it is called.
    '''
    generator = iter(input_list)
    def mock_input(prompt=''):
        print(prompt)
        return next(generator)
    return mock_input

def skip_unless_callable(function_name):
    '''
    Helper function to test if the student has defined the relevant function.
    This is meant to be used as a decorator.
    
    Params:
        function_name (str): The name of the function to test in student_main.
    Returns:
        function (x=>x): Either the identity function (unchanged), or a
                         unittest.skip function to let you skip over the
                         function's tests.
    '''
    if FINAL_MODE:
        return lambda func: func
    msg = ("You have not defined `{0}` in {1} as a function."
           ).format(function_name, STUDENT_FILENAME)
    if hasattr(student_main, function_name):
        if callable(getattr(student_main, function_name)):
            return lambda func: func
        #print(msg)
        return unittest.skip(msg)
    #print(msg)
    return unittest.skip(msg)

def wrong_output(context, when):
    return ("Your {} function printed the wrong stuff.\n"
            "This happened when I tried the {}.\n "
            "Read the Output Diff above, checking the start of "
            "each line for the symbols +, -, and ?.\n"
            "Each of these symbols have a specific meaning:\n"
            "  + means a line you need to REMOVE\n"
            "  - means a line you need to ADD\n"
            "  ? means a line you need to CHANGE\n"
            "Also look for ^ symbols to indicate individual characters "
            "that you need to change.").format(context, when)

# Prevent certain code constructs
class ProjectRulesViolation(Exception):
    pass

# No cheap built-ins
def no_builtins_exception(name):
    def f(*args, **kwargs):
        raise ProjectRulesViolation('Error! You seem to have used a builtin function.')
    return f

def human_type(a_value):
    return {
            list: 'List',
            dict: 'Dict',
            int: 'Integer',
            str: 'String',
            float: 'Float',
            bool: 'Boolean'
            }.get(type(a_value), type(a_value))

class TestBase(unittest.TestCase):
    maxDiff = None
    
    def make_feedback(self, msg, **format_args):
        return ("\n\nFeedback:\n"+
                textwrap.indent(msg.format(function=self.shortDescription(),
                                           **format_args), '  '))
    
    def run_function(self, function, args=None, prompter=None):
        if prompter is None:
            prompter = make_inputs('')
        if args is None:
            args = []
        input_failed = False
        result = None
        with patch('sys.stdout', new=io.StringIO()) as captured_output:
            with patch('builtins.input', prompter):
                with patch('time.sleep', return_value=None):
                    try:
                        result = function(*args)
                    except StopIteration:
                        input_failed = True
        student_output = captured_output.getvalue()
        return result, student_output, input_failed
    
class KeyError_(KeyError):
    #def __init__(self, *args):
    #    self.args = args
    def __str__(self):
        return BaseException.__str__(self)

@contextlib.contextmanager
def improve_runtime_exception(function, **parameters):
    parameters = copy.deepcopy(parameters)
    try:
        yield
    except Exception as e:
        defs = ""
        for key, value in parameters.items():
            defs += "{} = {}\n".format(key, pprint.pformat(value, indent=2, compact=True))
        vs = ", ".join(parameters.keys())
        code = "{defs}{name}({vs})".format(name=function, defs=defs, vs=vs)
        code = textwrap.indent(code, "    ")
        if isinstance(e, KeyError):
            new_args = (repr(e.args[0])+".\n\nThe error above occurred when I ran:\n"+code,)
            new_except = KeyError_(*new_args)
            new_except.__cause__ = e.__cause__
            new_except.__traceback__ = e.__traceback__
            new_except.__context__  = e.__context__ 
            raise new_except from None
        else:
            e.args = (e.args[0]+".\n\nThe error above occurred when I ran:\n"+code,)
            raise e
    
class TestInitial(TestBase):
    @skip_unless_callable('get_initial_state')
    def test_get_initial_state(self):
        ''' get_initial_state '''
        with improve_runtime_exception('get_initial_state'):
            result, output, _ = self.run_function(student_main.get_initial_state)
        # Returned dictionary
        msg = self.make_feedback("{function}() must return a Dictionary.\n"
                                 "Instead it has returned a {t}",
                                 t=human_type(result))
        self.assertIsInstance(result, dict, msg=msg)
        # Check 'game status' field
        msg = self.make_feedback("{function}() must have a key named 'game status'.")
        self.assertIn('game status', result, msg=msg)
        msg = self.make_feedback("{function}() 'game status' must be 'playing'.\n"
                                 "Instead it is '{game_status}'.",
                                 game_status=result['game status'])
        self.assertEqual(result['game status'], 'playing', msg=msg)
        # Check 'location' field
        msg = self.make_feedback("{function}() must have a key named 'location'.")
        self.assertIn('location', result, msg=msg)
        msg = self.make_feedback("{function}() 'location' must be a String.\n"
                                 "Instead it is a {t}.",
                                 t=human_type(result['location']))
        self.assertIsInstance(result['location'], str, msg=msg)
        # Check minimum number of fields
        msg = self.make_feedback("{function}() must return a Dictionary with at least 4 keys.\n"
                                 "Instead it has {length}:\n  {keys}",
                                 length=len(result.keys()),
                                 keys="\n  ".join(map(repr, result.keys())))
        self.assertGreaterEqual(len(result.keys()), 4, msg=msg)
    
    @skip_unless_callable('print_introduction')
    def test_print_introduction(self):
        ''' print_introduction '''
        with improve_runtime_exception('print_introduction'):
            result, output, _ = self.run_function(student_main.print_introduction)
        # Check that something was printed
        msg = self.make_feedback("{function}() must print something.")
        self.assertNotEqual(output, "", msg=msg)
    
class TestComponents(TestBase):
    
    def setUp(self):
        self.player, output, _ = self.run_function(student_main.get_initial_state)
    def tearDown(self):
        self.player = None
    
    @skip_unless_callable('print_current_state')
    def test_print_current_state(self):
        ''' print_current_state '''
        
        with improve_runtime_exception('print_current_state', player=self.player):
            result, output, _ = self.run_function(student_main.print_current_state,
                                                  args=[self.player])
        # Check that something was printed
        msg = self.make_feedback("{function}(get_initial_state()) must print something.")
        self.assertNotEqual(output, "", msg=msg)
        # Check that the location was printed
        msg = self.make_feedback("{function}(get_initial_state()) must print the player's location."
                                 "\nI expected to see the string {location!r}."
                                 "\nBelow you can see what I found instead:\n"+
                                 textwrap.indent(output, ' |  '),
                                 location=self.player['location'])
        self.assertIn(self.player['location'], output, msg=msg)
        
    @skip_unless_callable('get_options')
    def test_get_options(self):
        ''' get_options '''
        with improve_runtime_exception('get_options', player=self.player):
            result, output, _ = self.run_function(student_main.get_options,
                                                  args=[self.player])
        # Check that a list was returned
        msg = self.make_feedback("{function}() must return a List.\n"
                                 "Instead it has returned a {t}",
                                 t=human_type(result))
        self.assertIsInstance(result, list, msg=msg)
        # Check that it contains strings
        msg = self.make_feedback("{function}() must return a non-empty List.\n"
                                 "Instead the list was empty")
        self.assertTrue(result, msg=msg)
        msg = self.make_feedback("{function}() must return a List of Strings.\n"
                                 "Instead it returned {t!r}.",
                                 t=result)
        for index, item in enumerate(result):
            self.assertIsInstance(item, str, msg=msg)
    
    @skip_unless_callable('print_options')
    def test_print_options(self):
        ''' print_options '''
        command_tests = [['home', 'second door', 'upstairs'],
                         ['open the door'],
                         ['attack', 'defend']]
        for command_test in command_tests:
            with improve_runtime_exception('print_options', options=command_test):
                result, output, _ = self.run_function(student_main.print_options,
                                                      args=[command_test])
            for command in command_test:
                # Assert that the command is as expected
                msg = self.make_feedback("{function}({args!r})\n"
                                         "Expected it to print {command!r} somewhere.\n"
                                         "\nBelow you can see what I found instead:\n"+
                                         textwrap.indent(output, ' |  '),
                                         args=command_test,
                                         command=command)
                self.assertIn(command.lower(), output.lower(), msg=msg)
    @skip_unless_callable('get_user_input')
    def test_get_user_input(self):
        ''' get_user_input '''
        # Try reasonable, valid options
        command_tests = [([], ['home', 'second door', 'upstairs'], 'home'),
                         ([], ['open the door'], 'open the door'),
                         (['hide', 'run'], ['attack', 'defend'], 'attack'),
                         (['wait', 'act', 'item'], ['mercy'], 'mercy'),
                         (['quit'], ['home'], 'quit'),
                         (['wait', 'act', 'item', 'quit'], ['home'], 'quit'),
                         (['wait', 'quit'], ['mercy'], 'quit')]
        for bad_commands, command_test, expected in command_tests:
            input_sequence = bad_commands + [command_test[0]]
            inputs = make_inputs(*input_sequence)
            with improve_runtime_exception('get_user_input', options=command_test):
                result, output, inf = self.run_function(student_main.get_user_input,
                                                        args=[command_test],
                                                        prompter=inputs)
            # Input failure
            msg = self.make_feedback("{function}({args!r})\n"
                                     "Failed to terminate after the following valid inputs:\n"
                                     "  {i}",
                                     args=command_test,
                                     result=result,
                                     command = expected,
                                     i=', '.join(map(repr, input_sequence)))
            self.assertFalse(inf, msg=msg)
            # Assert that it is actually a string
            msg = self.make_feedback("{function}({args!r})\n"
                                     "I typed the inputs {i}.\n"
                                     "Expected it to return a string.\n"
                                     "Instead, it returned {result!r}.",
                                     args=command_test,
                                     result=result,
                                     i=', '.join(map(repr, input_sequence))
                                     )
            self.assertIsInstance(result, str, msg=msg)
            # Incorrect return value
            msg = self.make_feedback("{function}({args!r})\n"
                                     "I typed the inputs {i}.\n"
                                     "Expected it to return {command!r}.\n"
                                     "Instead, it returned {result!r}.",
                                         args=command_test,
                                         result=result,
                                         command = expected,
                                         i=', '.join(map(repr, input_sequence)))
            self.assertEqual(expected.lower().strip(), 
                             result.lower().strip(), msg=msg)
    
    @skip_unless_callable('process_command')
    def test_process_command(self):
        ''' process_command '''
        with improve_runtime_exception('process_command', command='quit', 
                                       player=self.player):
            result, output, _ = self.run_function(student_main.process_command,
                                                  args=['quit', self.player])
        # Don't return anything
        msg = self.make_feedback("{function}('quit', get_initial_state())\n"
                                 "Should not return anything.\n"
                                 "Instead, it returned {result!r}",
                                 result=result)
        self.assertEqual(result, None, msg=msg)
        # Successfully mutate player state
        msg = self.make_feedback("{function}('quit', get_initial_state())\n"
                                 "Should retain a key named 'game status'.\n"
                                 "But that key appears to be missing.")
        self.assertIn('game status', self.player, msg=msg)
        msg = self.make_feedback("{function}('quit', get_initial_state())\n"
                                 "Has a key named 'game status'.\n"
                                 "But that key's value is not a string.")
        self.assertIsInstance(self.player['game status'], str, msg=msg)
        msg = self.make_feedback("{function}('quit', get_initial_state())\n"
                                 "The value associated with the 'game status' key\n"
                                 "should now be 'quit'. Instead it is {actual!r}.",
                                 actual=self.player['game status'])
        self.assertEqual(self.player['game status'].lower().strip(), 'quit', msg=msg)
    
    @skip_unless_callable('print_game_ending')
    def test_print_game_ending(self):
        ''' print_game_ending '''
        with improve_runtime_exception('print_game_ending', player=self.player):
            result, output, _ = self.run_function(student_main.print_game_ending,
                                                  args=[self.player])
        # Check that something was printed
        msg = self.make_feedback("{function}(get_initial_state()) must print something.")
        self.assertNotEqual(output, "", msg=msg)
        
class TestPaths(TestBase):
    def check_path_variable(self, name):
        # Variable exists
        msg = self.make_feedback("You have not created a variable named `{name}`.", name=name)
        self.assertTrue(hasattr(student_main, name), msg=msg)
        NAME_VALUE = getattr(student_main, name)
        # Variable is a list
        msg = self.make_feedback("Your `{name}` does not have a list value.", name=name)
        self.assertIsInstance(NAME_VALUE, list, msg=msg)
        # Variable is a list of strings
        msg = self.make_feedback("Your `{name}` does not have only string values.",
                                 name=name)
        for value in NAME_VALUE:
            self.assertIsInstance(value, str, msg=msg)
        # Variable is a non-empty list of strings
        msg = self.make_feedback("Your `{name}` is empty. It must have at least one command.",
                                 name=name)
        self.assertTrue(NAME_VALUE, msg=msg)
    def test_win_path(self):
        ''' WIN_PATH '''
        self.check_path_variable("WIN_PATH")
        
    def test_lose_path(self):
        ''' LOSE_PATH '''
        self.check_path_variable("LOSE_PATH")
        
class TestFunctionality(TestBase): 
    #def test_basic_functionality(self):
    #    self.assertTrue(True, msg="You get one free point!")
        
    def test_win_lose_quit(self):
        ''' Game Functionality (winning and losing) '''
        WIN_PATH = student_main.WIN_PATH
        won = self.execute_path(WIN_PATH)
        LOSE_PATH = student_main.LOSE_PATH
        lost = self.execute_path(LOSE_PATH)
        quited = self.execute_path(['quit'])
        combos = [("Win", "Lose", won, lost),
                  ("Win", "Quit", won, quited),
                  ("Lost", "Quit", lost, quited)]
        for cn1, cn2, c1, c2 in combos:
            msg = self.make_feedback("Your game displays the same message for both\n"+
                                     "the {} and {} paths:\n".format(cn1, cn2)+
                                     " {}:\n".format(cn1)+
                                     textwrap.indent(c1, ' |  ')+
                                     " {}:\n".format(cn2)+
                                     textwrap.indent(c2, ' |  '))
            self.assertNotEqual(c1, c2, msg=msg)
        
    def execute_path(self, path):
        path_choice = make_inputs(*path)
        # Print out an introduction
        with improve_runtime_exception('print_introduction'):
            _, output, inf0 = self.run_function(student_main.print_introduction)
        # make the initial state
        with improve_runtime_exception('get_initial_state'):
            the_player, output, inf1 = self.run_function(student_main.get_initial_state)
        # Check victory or defeat
        while the_player['game status'] == 'playing':
            # Give current state
            with improve_runtime_exception('print_current_state', player=the_player):
                _, output, inf2 = self.run_function(student_main.print_current_state,
                                                    args=[the_player])
            # Get options
            with improve_runtime_exception('get_options', player=the_player):
                available_options, output, inf3 = self.run_function(student_main.get_options,
                                                                    args=[the_player])
            # Give next options
            with improve_runtime_exception('print_options', options=available_options):
                _, output, inf4 = self.run_function(student_main.print_options,
                                                    args=[available_options])
            # Get Valid User Input
            with improve_runtime_exception('get_user_input', options=available_options):
                chosen_command, output, inf5 = self.run_function(student_main.get_user_input,
                                                                 args=[available_options],
                                                                 prompter=path_choice)
            # Process Comands and change state
            with improve_runtime_exception('process_command', command=chosen_command,
                                           player=the_player):
                _, output, inf6 = self.run_function(student_main.process_command,
                                                    args=[chosen_command, the_player])
            if any((inf2, inf3, inf4, inf5, inf6)):
                break
        # Give user message
        with improve_runtime_exception('print_game_ending', player=the_player):
            _, final_output, inf7 = self.run_function(student_main.print_game_ending,
                                                      args=[the_player])
        # any failures
        if any((inf0, inf1, inf2, inf3, inf4, inf5, inf6, inf7)):
            failing_function = ('print_introduction' if inf0
                                else 'get_initial_state' if inf1
                                else 'print_current_state' if inf2
                                else 'get_options' if inf3
                                else 'print_options' if inf4
                                else 'get_user_input' if inf5
                                else 'process_command' if inf6
                                else 'print_game_ending' if inf7
                                else '*unknown?*')
            msg = self.make_feedback("Your game did not end when I "+
                                     "ran I entered the following "+
                                     "commands:\n  "+
                                     ', '.join(map(repr, path))+
                                     "\nI ran out of commands on the {} function."
                                     .format(failing_function))
            self.fail(msg)
        return final_output
    
    def setUp(self):
        result, output, _ = self.run_function(student_main.get_initial_state)
        self.player = result
    def tearDown(self):
        self.player = None

_reject_traceback_file_pattern = re.compile(r'[./|C:\\]')
class TestSuccessHolder(unittest.TextTestResult):
    def __init__(self, stream, descriptions, verbosity):
        super(TestSuccessHolder, self).__init__(stream, descriptions, verbosity)
        self.successes = []
    def addSuccess(self, test):
        super(TestSuccessHolder, self).addSuccess(test)
        self.successes.append(test)
    @unittest.result.failfast
    def addError(self, test, err):
        #print(repr(self._exc_info_to_string(err, test)))
        #self.errors.append((test, self._exc_info_to_string(err, test)))
        self.errors.append((test, self._exc_info_to_string(err, test)))
        #*self.__populateWithError(
        self._mirrorOutput = True
        if self.showAll:
            self.stream.writeln("ERROR")
        elif self.dots:
            self.stream.write('E')
            self.stream.flush()
    def _is_relevant_tb_level(self, tb):
        current_directory = os.path.dirname(os.path.realpath(THIS_FILE))
        filename, lineno, function_name, _ = traceback.extract_tb(tb, limit=1)[0]
        if filename == THIS_FILE:
            return True
        if filename.startswith(current_directory):
            return False
        if filename.startswith('.'):
            return False
        if not os.path.isabs(filename):
            return False
        return True
        #return '__unittest' in tb.tb_frame.f_globals
    '''
    def _exc_info_to_string(self, err, test):
        """Converts a sys.exc_info()-style tuple of values into a string."""
        exctype, value, tb = err
        # Skip test runner traceback levels
        while tb and self._is_relevant_tb_level(tb):
            tb = tb.tb_next

        if exctype is test.failureException:
            # Skip assert*() traceback levels
            length = self._count_relevant_tb_levels(tb)
        else:
            length = None
        tb_e = traceback.TracebackException(
            exctype, value, tb, limit=length, capture_locals=self.tb_locals)
        print(repr(exctype))
        sys.stdout.flush()
        msgLines = list(tb_e.format())

        if self.buffer:
            output = sys.stdout.getvalue()
            error = sys.stderr.getvalue()
            if output:
                if not output.endswith('\n'):
                    output += '\n'
                msgLines.append(unittest.result.STDOUT_LINE % output)
            if error:
                if not error.endswith('\n'):
                    error += '\n'
                msgLines.append(unittest.result.STDERR_LINE % error)
        return ''.join(msgLines)'''
        
UNIT_TEST_TYPES = [('successes', 'Success!'), 
                   ('skipped', 'Skipped (function not defined)'), 
                   ('failures', 'Test failed'), 
                   ('errors', 'Test error (your code has an error!)'),
                   ('unexpectedSuccesses', 'Unexpected success'), 
                   ('expectedFailures', 'Expected failure')]


def run_tests():
    '''
    Only run the main test suite if the component functions all pass.
    '''
    runner = unittest.TextTestRunner(resultclass=TestSuccessHolder)
    phases = [("Initial", TestInitial), 
              ("Components (Do the functions work?)", TestComponents), 
              ("Paths (Did you define the path variables?)", TestPaths), 
              ("Functionality (Can I play your game?)", TestFunctionality)]
    success = True
    total_cases = 0
    for number, (name, phase) in enumerate(phases):
        if not FINAL_MODE:
            print("#"*70)
            print("Testing Phase {}: {}".format(number, name))
            print("Summary: ", end="")
        sys.stderr.flush()
        sys.stdout.flush()
        phase_suite = unittest.TestSuite()
        phase_suite.addTest(unittest.TestLoader().loadTestsFromTestCase(phase))
        total_cases += phase_suite.countTestCases()
        result = runner.run(phase_suite)
        for UNIT_TEST_TYPE, MESSAGE in UNIT_TEST_TYPES:
            for case in getattr(result, UNIT_TEST_TYPE):
                if isinstance(case, tuple):
                    case = case[0]
                print("\t", case.shortDescription()+":", MESSAGE)
        success = success and (result.wasSuccessful() and not result.skipped)
        if not FINAL_MODE and not success:
            break
    sys.stderr.flush()
    sys.stdout.flush()
    if success:
        print("")
        print("CONGRATULATIONS! Your solution passes all the unit tests.")
        print("Clean and organize your code, so that it looks nice.")
        print("Check the style guide for recommendations on organization.")
        print("Please make sure your game is at least a little creative.")
        print("Then, submit on Web-CAT.")
        print("Great work on writing all that code :)")


###########################################################################
#                            START THE PROGRAM                            #
###########################################################################
if __name__ == "__main__":
    if len(sys.argv) > 1:
        choice = sys.argv[1].lower().strip()
    else:
        choice = input("Type 'play' to play Zoo Escape or 'test' to run the tests: ").lower().strip()
    if choice == "test":
        run_tests()
    else:
        main()

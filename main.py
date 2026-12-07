import random
import math
from collections import Counter
import json

####FUNCTION TO CLEAR TERMINAL WHEN NEEDED
import os
def clear():
    os.system("cls" if os.name == 'nt' else 'clear' )
############################################
single_pc_host = True
debug_mode = False
if debug_mode == True:
    single_pc_host = False
######################## DEBUG MODEE AND SINGLE_PC_HOST
def debugprint(anystring):
    if debug_mode == True:
        print(anystring)
debugprint('debugprint is enabled')

#path to the scenarios csv file
base_dir = os.path.dirname(os.path.abspath(__file__))      #get the directory of the current file
data_dir = os.path.join(base_dir, "scenarios")                   #data/ folder
os.makedirs(data_dir, exist_ok=True)                       #create the folder if it is missing
custom_scenarios_file = os.path.join(data_dir, "custom_scenarios.json")     

#ask if custom scenarios
custom_scenario = input('do u want custom scenarios (n means genAI scenarios)? (y/n): ').strip().lower()
#convert the answer into a true or false value
if custom_scenario == 'y':
    custom_scenario = True
else:
    custom_scenario = False

#ask users for how many players
#keep asking until a positive whole number is entered
def get_integer_input(thing):
    x = 0
    while x <= 0:
        try:
            #read the response and convert it to an integer
            x = int(input(f'how many {thing}: '))
        except ValueError:
            print('invalid')
            continue

        #reject zero and negative values
        if x <= 0:
            print('invalid')

    return x


#get and display the number of players
players = get_integer_input('players')
print(players)


#number of impostors, maybe default
#ask whether to use the default count or enter a custom count
imposters = 0
while True:
    choice = input('default impostors? (y/n): ').strip().lower()
    if choice == 'y':
        #round up to one impostor for every five players
        imposters = math.ceil(players / 5)
        break
    if choice == 'n':
        #ask for a custom impostor count
        imposters = get_integer_input('mafias')
        if imposters >= players:
            print('Mafias must be fewer than total players.')
            continue
        break
    print('invalid')


#ask whether to include the detective role
det_exists = input('do u want a detective? (y/n): ').strip().lower()
#convert the answer into a true or false value
if det_exists == 'y':
    det_exists = True
else:
    det_exists = False


#ask whether to include the doctor role
doc_exists = input('do u want a doctor? (y/n): ').strip().lower()
#convert the answer into a true or false value
if doc_exists == 'y':
    doc_exists = True
else:
    doc_exists = False


#create a list of player names
#ask for one name per player and save the names in order
player_names = []
while players > 0:
    #keep track of how many player names are still needed
    players = players - 1
    cur_name = input(f'name of player {len(player_names) + 1} : ').strip()
    player_names.append(cur_name)


#display the names and the number of impostors
print(player_names)
debugprint(f'{imposters} imposters')


#assign impostor role, dont use players variable after this
#role numbers match the players' positions, starting at 1
mafias = []
while len(mafias) < imposters:
    #choose a player number at random
    cur_impostor = random.randint(0, len(player_names)-1)
    #add the number if it is not already in the list
    if cur_impostor in mafias:
        continue
    else:
        mafias.append(cur_impostor)
        debugprint(f'{player_names[cur_impostor]} has been made a mafia')


#keep choosing until a player who is not an impostor is found
det = None
available_for_det = [i for i in range(len(player_names)) if i not in mafias]
if det_exists and available_for_det:
    while True:
        #try a random player index
        possible_det = random.randint(0, len(player_names) - 1)
        if possible_det in mafias:
            continue
        else:
            det = possible_det
            debugprint(f'{player_names[det]} has been made the detective')
            break
elif det_exists:
    det_exists = False
    debugprint('Not enough non-mafia players for a detective.')


#keep choosing until a player number passes the checks below
doc = None
available_for_doc = [
    i for i in range(len(player_names))
    if i not in mafias and (not det_exists or i != det)
]
if doc_exists and available_for_doc:
    while True:
        #try a random player index
        possible_doc = random.randint(0, len(player_names) - 1)
        #reject impostor numbers and accept other numbers
        if possible_doc in mafias:
            continue
        if det_exists:
            #check whether this number matches the detective
            if possible_doc == det:
                continue
            else:
                doc = possible_doc
                debugprint(f'{player_names[doc]} has been made the doctor')
                break
        else:
            doc = possible_doc
            debugprint(f'{player_names[doc]} has been made the doctor')
            break
elif doc_exists:
    doc_exists = False
    debugprint('Not enough non-mafia players for a doctor.')


#now we have a player_names list, mafias (index list), det, doc
#display the player numbers selected for each role
try:
    #clear()
    debugprint(f"player names are {player_names}\nthe index for mafia is {mafias}\nthe detective index is {det}\nthe doctor index is {doc}")

    round = 1

    try:
        with open(custom_scenarios_file, "r", encoding="utf-8") as f:
            custom_scenarios = json.load(f)
    except FileNotFoundError:
        custom_scenarios = []
    except json.JSONDecodeError:
        print("Warning: custom_scenarios.json has a syntax error.")
        custom_scenarios = []

    while True:
        if single_pc_host: clear()
        LLM_scenario = " "
        game_string = ""

        save_correct = False
        check_correct = False

        print(f"---ROUND {round}---")
        for i in range(len(player_names)):
            if player_names[i] is not None:
                print(f"Player {i+1}: {player_names[i]}")

        who_to_kill = input("Mafias! Who do you wanna kill: ").strip()
        while who_to_kill not in player_names or who_to_kill == "" or player_names.index(who_to_kill) in mafias:
            print("Invalid target! Choose a living player who is not a Mafia.")
            who_to_kill = input("Mafias! Who do you wanna kill: ").strip()
        if single_pc_host: clear()
        killed_index = player_names.index(who_to_kill)
        killed_player = who_to_kill
        game_string = f"{killed_player} was killed!"

        if doc_exists:
            if single_pc_host:
                clear()
                print(f"---ROUND {round}---")
            for i in range(len(player_names)):
                if player_names[i] is not None:
                    print(f"Player {i+1}: {player_names[i]}")
            who_to_save = input("Doctor! Who do you wanna save: ").strip()
            while who_to_save not in player_names or who_to_save == "":
                print("That player is not in the game!")
                who_to_save = input("Doctor! Who do you wanna save: ").strip()
            
            if who_to_save == killed_player:
                save_correct = True
                game_string += " But was saved by the doctor!"
            else:
                player_names[killed_index] = None  #only kill them if the doctor misses
                game_string += f" Unfortunately doctor couldn't save {killed_player}!"
        else:
            player_names[killed_index] = None  #kill them immediately if there is no doctor


        if det_exists:
            if single_pc_host:
                clear()
                print(f"---ROUND {round}---")
            for i in range(len(player_names)):
                if player_names[i] is not None:
                    print(f"Player {i+1}: {player_names[i]}")
            who_to_check = input("Detective! Who do you think is the mafia: ").strip()
            while who_to_check not in player_names or who_to_check == "":
                print("That player is not in the game!")
                who_to_check = input("Detective! Who do you think is the mafia: ").strip()
            
            checked_index = player_names.index(who_to_check)
            if checked_index in mafias:
                check_correct = True
                game_string += " And detective guessed right!"
            else:
                game_string += " And detective guessed wrong!"

        if single_pc_host: clear()
        target_event = "save" if save_correct else "kill"

        if custom_scenario:
            LLM_scenario = game_string
            random.shuffle(custom_scenarios)
            for scenario in custom_scenarios:
                if scenario.get("event") != target_event:
                    continue
                LLM_scenario = scenario["event_text"].format(victim=killed_player)
                break

        debugprint(game_string)
        ai_prompt = (
            "IMAGINE YOU ARE A MAFIA GAME HOST, NOW GENERATE A MAFIA GAME FUN "
            "SCENARIO (JUST UNDER A PARAGRAPH AND NO NAME FOR DOCTOR) FOR THIS "
            "ROUND I WILL ATTATCH THE GAME RESULT STRING ALONG IN NEXT LINE: "
            + game_string
        )
        if not custom_scenario:
            try:
                from ai_api import ai_generate
                LLM_scenario = ai_generate(ai_prompt)
            except Exception as e:
                print(f"LLM generation failed ({e}); using the game summary instead.")
                LLM_scenario = game_string

        print(f"{LLM_scenario}")


        vote_list = []
        print("VOTING TIME!")
        for player in player_names:
            if player is not None:
                vote = input(f"{player}! Who do you want to vote for: ").strip()
                while vote not in player_names or vote == "":
                    print("That player is not in the game")
                    vote = input(f"{player}! Who do you want to vote for: ").strip()
                vote_list.append(vote)

        vote_count = Counter(vote_list)
        debugprint(vote_count)
        if single_pc_host: clear()
        #access all values to find the highest vote count
        max_votes = max(vote_count.values())

        #loop through keys and values to find everyone with max_votes
        top_voted = [name for name, count in vote_count.items() if count == max_votes]

        if len(top_voted) == 1:
            voted_out = top_voted[0]
            voted_out_index = player_names.index(voted_out)
            player_names[voted_out_index] = None  #eliminate the player
            print(f"{voted_out} was voted out with {max_votes} votes!")
        else:   
            print(f"It's a tie between {', '.join(top_voted)}! No one was eliminated.")



        alive_players = [p for p in player_names if p is not None]
        alive_mafias = [m for m in mafias if player_names[m] is not None]
        
        if len(alive_mafias) == 0:
            print("Civilians Win!")
            break
        elif len(alive_players) <= len(alive_mafias) * 2:
            print("Mafias Win!")
            break
        input("\nPress Enter to continue to the next round...")
        round += 1
except NameError:
    #avoid an error if an optional role was not assigned
    a = 0
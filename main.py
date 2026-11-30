import random
import math

####FUNCTION TO CLEAR TERMINAL WHEN NEEDED
import os
def clear():
    os.system("cls" if os.name == 'nt' else 'clear' )
###
debug_mode = True
def debugprint(anystring):
    if debug_mode == True:
        print(anystring)
debugprint('debugprint is enabled')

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
    cur_name = input(f'name of player {len(player_names) + 1} : ')
    player_names.append(cur_name)


#display the names and the number of impostors
print(player_names)
print(imposters, 'imposters')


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
while det_exists:
    #try a random player index
    possible_det = random.randint(0, len(player_names) - 1)
    if possible_det in mafias:
        continue
    else:
        det = possible_det
        debugprint(f'{player_names[det]} has been made the detective')
        break


#keep choosing until a player number passes the checks below
doc = None
while doc_exists:
    #try a random player index
    possible_doc = random.randint(0, len(player_names) - 1)
    print(possible_doc + 1)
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


#now we have a player_names list, mafias (index list), det, doc
#display the player numbers selected for each role
try:
    #clear()
    debugprint(f"player names are {player_names}\nthe index for mafia is {mafias}\nthe detective index is {det}\nthe doctor index is {doc}")

    round = 1
    while True:
        LLM_scenario = " "
        game_string = ""

        print(f"---ROUND {round}---")
        for i in range(len(player_names)):
            if player_names[i] is not None:
                print(f"Player {i+1}: {player_names[i]}")

        who_to_kill = input("Mafias! Who do you wanna kill: ")
        killed_index = -1
        killed_player = None
        for idx, player in enumerate(player_names):
            if player is not None and who_to_kill == player:
                killed_index = idx
                killed_player = player
                player_names[idx] = None
                game_string = f"{killed_player} was killed!"
                break

        if killed_player is None:
            game_string = "No one was killed tonight."

        if doc_exists:
            who_to_save = input("Doctor! Who do you wanna save: ")
            if killed_player is not None and who_to_save == killed_player:
                save_correct = True
                player_names[killed_index] = killed_player
                game_string = game_string + f" But was saved by the doctor!"
            else:
                if killed_player is not None:
                    game_string = game_string + f" Unfortunately doctor couldnt save {killed_player}!"

        if det_exists:
            who_to_check = input("Detective! Who do you think is the mafia: ")
            checked_index = player_names.index(who_to_check) if who_to_check in player_names else -1
            if checked_index in mafias:
                check_correct = True
                game_string = game_string + f" And detective guessed right!"
            else:
                game_string = game_string + f" And detective guessed wrong!"

        print(LLM_scenario)
        debugprint(game_string)

        round = round + 1
except NameError:
    #avoid an error if an optional role was not assigned
    a = 0
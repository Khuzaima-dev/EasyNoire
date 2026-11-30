import random
import math




#ask users for how many players
def get_integer_input(thing):
        
    x = 0
    while x <= 0:
        try:
            x = int(input(f'how many {thing}: '))
        except ValueError:
            print('invalid')
            continue
        if x <= 0:
            print('invalid')
    return x
        
players = get_integer_input('players')
print(players)


#number of impostors, maybe default
imposters = 0
imposters = input('default impostors? y/n: ')
if imposters == 'y':
    imposters = math.ceil(players/5)
if imposters == 'n':
    imposters = get_integer_input('mafias')

det_exists = input('do u want a detective? (y/n): ')
if det_exists == 'y':
    det_exists = True
else:   det_exists = False
doc_exists = input('do u want a doctor? (y/n): ')
if doc_exists == 'y':
    doc_exists = True
else: doc_exists = False

#create a list of player names
player_names = []
while players > 0:
    players = players - 1
    cur_name = input(f'name of player {len(player_names) + 1} : ')
    player_names.append(cur_name)

print(player_names)
print(imposters,'imposters')

#assign impostor role, dont use players variable after this
for i in range(1, imposters+1):
    mafias = []
    cur_impostor = random.randint(1, len(player_names))
    if cur_impostor in mafias:
        continue
    else:
        mafias.append(cur_impostor)

while det_exists:
    possible_det = random.randint(1,len(player_names))
    if possible_det in mafias:
        continue
    else: det = possible_det; break

while doc_exists:
    possible_doc = random.randint(1,len(player_names))
    if possible_doc in mafias:
        if det_exists:
            if possible_doc == det:
                continue
            continue
        continue
    else: doc = possible_doc; break

#now we have a player_names list, mafias (index list), det, doc
try:
    print(player_names, mafias, det, doc)
except NameError:
    a= 0
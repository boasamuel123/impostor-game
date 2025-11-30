# -*- coding: utf-8 -*-
import random
import time
print("===============================")
print('\nWELCOME TO THE impostor GAME')
print("\n===============================")

def counter(num):
    seconds = num
    total_seconds = seconds 

    try:
        while total_seconds > 0:
            mins, secs = divmod(total_seconds, 60)
            print(f"{mins:02d}:{secs:02d}", end="\r")
            time.sleep(1)
            total_seconds -= 1  
    except KeyboardInterrupt:
        print("\nCountdown canceled!")
        
 #gives amount of players playing
print('\n how many players are playing')
players = int(input())
names = [ ] 
for i in range(players):
    givenames =  input('\ninput name of player: ')
    names.append(givenames)
#roles that are in the game
mrole = 'imposter'
irole = 'inocent'
chosen_player = random.choice(names)
assignments = {name: irole for name in names}
assignments[chosen_player] = mrole
 
print("\nthe roles will now be shown in order that name where put in")
 #shows roles of each player 
for name, role in assignments.items():
     print(f'\n{name} is {role}')
     print("next role will be shown in 3 seconds")
     counter(3)

print("\nVote a player OUT. Each player votes once.\n")

# GAME LOOPS UNTIL IMPOSTOR IS VOTED OUT
while True:

    votes = {name: 0 for name in names}

    # each remaining player votes
    for i in range(len(names)):
        print(f"\n{names[i]}, it's your turn to vote.")
        vote = input("Vote OUT: ")

        while vote not in votes:
            print("Invalid name, try again.")
            vote = input("Vote OUT: ")

        votes[vote] += 1
        print("Vote counted!")

    print("\nVoting finished!")

    max_votes = max(votes.values())
    top_voted = [name for name, v in votes.items() if v == max_votes]

    # if tie → no elimination
    if len(top_voted) > 1:
        print("\nIt's a tie! No one was voted out.")
        print("New round starting...")
        counter(3)
        continue

    # player voted out
    voted_out = top_voted[0]
    print(f"\n{voted_out} was voted out with {max_votes} votes!")

    # check impostor
    if assignments[voted_out] == "imposter":
        print(f"\nThe impostor ({voted_out}) has been voted out!")
        print("Innocents WIN the game!")
        break  # END GAME

    # if not impostor → remove player and continue
    print("Impostor was NOT voted out.")
    names.remove(voted_out)
    print("\nRemaining players:", ", ".join(names))

    print("New round starting...")
    counter(3)

print("\n===============================")
print("Voting is over!")
print("===============================")

     
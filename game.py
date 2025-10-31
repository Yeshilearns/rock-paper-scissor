import random
game =("scissor","paper","rock")
DRAWS=WINS=LOSSES=0
while(True):
    print("======Are You READY?==========")
    print(f"LOSSES:{LOSSES},DRAWS:{DRAWS}, WINS:{WINS}")
    turn=input("Start! Scissor, Paper, Rock or \"0\" or \"exit\" to exit:").lower()
    
    if(turn=="0" or turn=="exit"): 
        print("BYEEEE!")
        break
    if turn not in game:
        print("Please enter valid input:")
        continue #starts from top i.e, proceed directly from the start of the loop
    computer=random.choice(game)
    print(f"Computer Picked:{computer}")
    if (computer=="scissor"):
        if(turn=="rock"):
            print("YOU WIN!")
            WINS+=1
            continue
        elif(turn=="scissor"):
            print("DRAW!")
            DRAWS+=1
            continue
        elif(turn=="paper"):
            print("Computer WON!")
            LOSSES+=1
            continue
    if(computer=="paper"):
        if(turn=="paper"):
            print("DRAW!")
            DRAWS+=1
            continue
        elif(turn=="scissor"):
            print("YOU WIN!")
            WINS+=1
            continue
        elif(turn=="rock"):
            print("COMPUTER WIN")
            LOSSES+=1
            continue
    if(computer=="rock"):
        if(turn=="rock"):
            print("DRAW!")
            DRAWS+=1
            continue
        if(turn=="paper"):
            print("YOU WIN")
            WINS+=1
            continue
        if(turn=="scissor"):
            print("computer win")
            LOSSES+=1
            continue




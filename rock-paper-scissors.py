import random
print("~~~ROCK PAPER SCISSORS~~~")
print("1.Best of 3")
print("2. Best of 5")
match_type=int(input("Enter you choice: "))
if match_type==1:
    winning_score=2
elif match_type==2:
    winning_score=3
else:
    print("Invalid choice")
    exit()
choices=["rock","paper","scissors"]
player_score=0
computer_score=0
while player_score<winning_score and computer_score<winning_score:
    print("~~~NEW ROUND~~~")
    player=input("Enter rock,paper or scissors: ").lower()
    computer=random.choice(choices)
    print("You chose: ",player)
    print("Computer chose: ",computer)
    if player==computer:
        print("It's a tie ")
    elif player=="rock" and computer=="scissors":
        print("You win this round!")
        player_score+=1
    elif player=="paper" and computer=="rock":
        print("You win this round!")
        player_score+=1
    elif player=="scissors" and computer=="paper":
        pint("You win this roind!")
        player_score+=1
    else:
        print("Comuter wins this round")
        computer_score+=1
    print("\nScore: ")
    print("You = ",player_score)
    print("Computer = ",computer_score)
if player_score==winning_score:
    print("\n YOU WON THE MATCH!")
else:
    print("\n COMPUTER WON THE MATCH!")
print("Thanks for playing")





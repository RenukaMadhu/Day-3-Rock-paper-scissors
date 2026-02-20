# Rock paper scissors
import random
print("welcome to rock ,paper,scissors")
choices=["rock","paper","scissors"]
user=input("enter rock,paper,or scissors:").strip().lower()
if user not in choices:
    print("invalid choice")
else:
    computer=random.choice(choices)
    print("computer choice:",computer)
    if user==computer:
        print("its a draw!")
    elif(user=="rock" and computer=="scissors")or\
        (user=="paper" and computer=="rock")or\
        (user=="scissor" and computer=="paper"):
        print("you won!")
    else:
        print("computer won!")
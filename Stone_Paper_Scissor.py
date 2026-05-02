import random as ran
print("\n-------Welcome to the Game---------\n")
print("     STONE -- PAPER -- SCISSOR\n")
print("Rules:\n1.Stone beats Scissor\n2.Scissor beats Paper\n3.Paper beats Stone\n4. First to 10 Points Wins\n\n")
item_list=['stone','paper','scissor']

your_score=0
computer_score=0
while (your_score!=10 and computer_score!=10):
    your_choice=input("Enter your choice(STONE/PAPER/SCISSOR):").lower()
    computer_choice=ran.choice(item_list)
    if your_choice in item_list:
        if your_choice == computer_choice:
            print(f"Your Choice: {your_choice}\nComputer Choice:{computer_choice}")
            print ("DRAW This Round!")
        elif your_choice== "paper":
            if computer_choice=="stone":
                print(f"Your Choice: {your_choice}\nComputer Choice:{computer_choice}\nYou Win This Round!")
                your_score+=1
            else:
                print(f"Your Choice: {your_choice}\nComputer Choice:{computer_choice}\nComputer Win This Round!")
                computer_score+=1
        elif your_choice== "stone":
            if computer_choice=="scissor":
                print(f"Your Choice: {your_choice}\nComputer Choice:{computer_choice}\nYou Win This Round!")
                your_score+=1
            else:
                print(f"Your Choice: {your_choice}\nComputer Choice:{computer_choice}\nComputer Win This Round!")
                computer_score+=1
        elif your_choice== "scissor":
            if computer_choice=="paper":
                print(f"Your Choice: {your_choice}\nComputer Choice:{computer_choice}\nYou Win This Round!")
                your_score+=1
            else:
                print(f"Your Choice: {your_choice}\nComputer Choice:{computer_choice}\nComputer Win This Round!")
                computer_score+=1
    else :
        print("INVALID INPUT!")
        
print("\n")
if your_score > computer_score:
    print(f"Your Score:{your_score}\nComputer Score:{computer_score}\nYOU WIN THE GAME!")
elif computer_score>your_score:
    print(f"Your Score:{your_score}\nComputer Score:{computer_score}\nCOMPUTER WIN THE GAME!")
else:
    print(f"Your Score:{your_score}\nComputer Score:{computer_score}\n BOTH ARE SAME SCORE\n DRAW THE GAME!")
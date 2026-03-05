import random
print("Welcome to rock,scissor,paper game")
print("1.rock")
print("2.scissor")
print("3.paper")
print("4.exit")
while True:
    computer_turn=random.randint(1,3)
    user_turn=int(input("Enter your choice:"))
    if user_turn==1:
         print("You choose rock")
         if computer_turn==1:
             print("It's a tie")
         elif computer_turn==2:
             print("You win")
         elif computer_turn=="3":
              print("You lose")
    elif  user_turn==2:
         print("You choose scissor")
         if computer_turn==1:
             print("You lose")
         elif computer_turn==2:
             print("It's a tie")
         elif computer_turn==3:
              print("You win")
    elif user_turn==3:
         print("You choose paper")
         if computer_turn==1:
             print("You win")
         elif computer_turn==2:
             print("You lose")
         elif computer_turn==3:
              print("It's a tie")
    elif user_turn==4:
        print("Goodbye!I enjoyed playing with you")
        break
    else:
        print("Invalid choice")
    choice=input("Do you want to play again? (yes/no): ")
    if choice.lower() == "yes":
        continue

        
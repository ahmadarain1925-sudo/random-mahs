import random

print("Welcome to rock, scissor, paper game")
print("1. rock")
print("2. scissor")
print("3. paper")
print("4. exit")

while True:
    computer_turn = random.randint(1,3)
    user_turn = int(input("Enter your choice: "))

   
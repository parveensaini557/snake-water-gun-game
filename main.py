import random

choices = ["snake", "water", "gun"]

computer = random.choice(choices)

user = input("Enter snake, water or gun: ").lower()

print("You chose:", user)
print("Computer chose:", computer)

if user == computer:
    print("It's a Draw!")

elif user == "snake" and computer == "water":
    print("You Win!")

elif user == "water" and computer == "gun":
    print("You Win!")

elif user == "gun" and computer == "snake":
    print("You Win!")

elif user in choices:
    print("Computer Wins!")

else:
    print("Invalid Choice!")
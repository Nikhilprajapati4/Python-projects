
import random

print("""Welcome to Stone, Paper, Scissors!

Please choose:
1 for Stone
2 for Paper
3 for Scissors
0 to Exit: 
""")

userscore = 0
computerscore = 0

while True:

    Choose = input("Choose : ")

    if Choose == "0":
        break

    if Choose not in ["1", "2", "3"]:
        print("Invalid choice! Please try again.")
        continue

    random_choice = random.randint(1, 3)

    print(f"Computer choice: {random_choice}")

    if Choose == str(random_choice):
        print("Draw! 😐")

        break

    elif (Choose == "1" and random_choice == 3) or \
         (Choose == "2" and random_choice == 1) or \
         (Choose == "3" and random_choice == 2):
        
        userscore += 1
        print(f"You won! 🎉{userscore}")

    else:
        computerscore += 1
        print(f"Computer won! 🤖{computerscore}")

print("\nGAME OVER!")
print(f"Final Your score: {userscore}")
print(f"Final Computer score: {computerscore}")

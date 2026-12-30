import random 

num = random.randint(1,100)
print(num)

tries = 0

while True :

    Guess = int(input("Guess a number between 1 and 100: "))

    tries += 1
    
    if Guess == num :

        break

    elif Guess < num :
        print("Your guess is low. Try again!")

    elif Guess > num :
        print("Your guess is high. Try again!")

print(f"👌👍You are right! after your {tries} tries.")
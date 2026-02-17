import random

print("Welcome to the Number Guessing Game!")
print("You have 3 attempts to guess the number between 0 and 500.\n")

attempt=1

num=random.randint(0,500)
while(attempt<=3):
    
    guess=int(input("Guess a number b/w 0 to 500: "))

    if num==guess:
        print("Correct! Number is",num,"Guessed in",attempt)
        break
    else:
        print("Incorrect! Try again")
    attempt=attempt+1
if attempt>3:
    print("Out of attempts, the number is",num)
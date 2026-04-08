import random

random_num = random.randint(0, 500)
attempts = 0
while True:
    attempts += 1
    user_guess = int(input("Guess btn (0 to 500) : "))

    if user_guess == random_num:
        print(f"you guessed it, it was {user_guess}, Took {attempts} attempts")
        break
    else:
        if user_guess < random_num:
            print("you guess is low, Try higher!")
        else:
            print("you guess is high, try lower!")
       

import random

random_num = random.randint(0, 500)
attempts = 0
max_attempts = 15

print(f"you have total '{max_attempts}' attempts to guess! ")

while True:
    attempts += 1
    while True:
         try:
           user_guess = int(input("Guess btn (0 to 500) : "))
           break
         except ValueError:
            print("that's not a number genius")

    if user_guess == random_num:
        print(f"you guessed it, it was {user_guess}, Took {attempts} attempts")
        break
    elif attempts == max_attempts:
        print(f"you lost! it was {random_num}")
        break
    else:
        if user_guess < random_num:
            print("you guess is low, Try higher!")
        else:
            print("you guess is high, try lower!")
       
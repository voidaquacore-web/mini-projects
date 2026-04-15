import random

def level():
    end = 0
    while True:
        level = input("Select Level: Easy(0 to 100) -> [e] | Medium(0 to 500) -> [m] | Hard(0 to 1000) -> [h] \n >" )
        if level in ["e", "m", "h"]:
            break
        else:
            print("Invaild Level, Choose again!")

    if level.lower() == "e":
        end = 100
    elif level.lower() == "m":
        end = 500
    else:
        end = 1000
    return end

def user_guess(attempts):
    while True:
     while True:
        attempts -= 1
        try:
            user_guess = int(input("Guess: "))
            break
        except ValueError:
            print("that's not a number genius")

     if user_guess == random_num:
        print(f"you guessed it, it was {user_guess}, Took {15 - +attempts} attempts")
        break
     elif attempts == 0:
        print(f"you lost! it was {random_num}")
        break
     else:
        if user_guess < random_num:
            print("you guess is low, Try higher!")
        else:
            print("you guess is high, try lower!")

while True:
    end = level()

    random_num = random.randint(0, end)
    max_attempts = 15

    print(f"you have total '{max_attempts}' attempts left to guess! ")

    user_guess(max_attempts)

    replay = input("Wanna play again? yes -> [y] | no -> [n]\n >")
   
    if replay.lower() == "n":
        print("sayonara!")
        break
   
       
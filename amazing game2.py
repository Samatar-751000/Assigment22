import random


#set the random,number
hidden_letter = random.choice("abcdefghijklmnopqrstuvwxyz")


for attempt in range(1,9):
    #ask the user to guess the hidden_number
    user_guess = input("guess the letter between a to z")

    #check the user number guess
    if user_guess == hidden_letter:
        print("you won!next step")
        break
    elif user_guess > hidden_letter:
        print("you guessed larger letter")
    elif user_guess < hidden_letter:
        print("you guessed lower letter")
    else:
        print("try again")


else:
    print("game over ")
    print("the hidden_letter is:",hidden_letter)

import random

def play_game():
    lucky_number = random.randint(1 , 50)

    while True:
        user_number = int(input("guess the lucky number: "))

        if user_number == lucky_number:
            print("you won. game over!!")
            break
        elif user_number < lucky_number:
            print("too low")
        else:
            print("too high")

    print("thank you for playing")



play_game()




from adafruit_circuitplayground.express import cpx
import random
from adafruit_circuitplayground import cp
import time


# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

player_score = 0
player_score2 = 0
dealer_score = 0
twen1_list = [1,2,3,4,5,6,7,8,9,10]

def play():
    global player_score, dealer_score
    player_score = 0
    dealer_score = 0

    print("\n     --------------------------------------------")
    print("Button A to Hit | Button B to Stay")

    while True:
        if cp.button_a:
            while cp.button_a:
                time.sleep(0.05)

            cp.pixels.fill((255, 0, 0))
            time.sleep(0.2)
            cp.pixels.fill((0, 0, 0))

            number = random.choice(twen1_list)
            player_score = player_score + number



            print(f"You drew: {number}")
            print(f"Your score: {player_score}")

            if player_score > 21:
                determine_winner()
                break
            elif player_score == 21:
                determine_winner()
                break

        elif cp.button_b:
            while cp.button_b:
                time.sleep(0.05)

            cp.pixels.fill((0, 0, 255))
            time.sleep(0.2)
            cp.pixels.fill((0, 0, 0))
            print("Stay")

            while dealer_score < 17:
                number = random.choice(twen1_list)
                dealer_score = dealer_score + number

                print(f"Dealer drew: {number}")
                print(f"Dealer score: {dealer_score}")

            determine_winner()
            break

        time.sleep(0.02)


def determine_winner():
    global player_score2

    print(f"Player Score: {player_score}")
    print(f"Dealer Score: {dealer_score}")

    if player_score > 21:
        print("You have lost. You have gone over 21.")
    elif player_score == 21:
        print("You have won with 21!")
        player_score2 += 2
    elif dealer_score > 21:
        print("You win, dealer bust")
        player_score2 += 1
    elif player_score == dealer_score:
        print("Tie")
    elif player_score > dealer_score:
        print("You have won!")
        player_score2 += 1
    else:
        print("You have lost, the dealer's score is higher")

    print(f"Your win score = {player_score2}")


while True:
    play()
    time.sleep(1)
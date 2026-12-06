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
player_ace = 0
player_score2 = 0
dealer_score = 0
dealer_ace = 0
add = 0

og_list = ["A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K",
              "A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K",
              "A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K",
              "A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K"]


def play():
    global player_score, dealer_score, add, player_ace, dealer_ace
    player_score = 0
    dealer_score = 0
    player_ace = 0
    dealer_ace = 0
    twen1_list = og_list.copy()

    print("\n     --------------------------------------------")
    print("Button A to Hit | Button B to Stay")

    while True:
        if cp.button_a:
            while cp.button_a:
                time.sleep(0.05)
            cp.pixels.fill((255, 0, 0))
            time.sleep(0.2)
            cp.pixels.fill((0, 0, 0))
            print("Hit")

            try:
                card = random.choice(twen1_list)
            except IndexError:
                print("The deck is empty. Starting a new round.")
                return
            if card  in [2,3,4,5,6,7,8,9,10]:
                add = card
            elif card in ["J" , "Q" , "K"]:
                add = 10
            elif card == "A":
                add = 11
                player_ace += 1

            player_score += add
            twen1_list.remove(card)

            while player_score > 21 and player_ace > 0:
                player_score -= 10
                player_ace -= 1

            print(f"You drew: {card}")
            print(f"Your Total: {player_score}")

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
                try:
                    card = random.choice(twen1_list)
                except IndexError:
                    print("The deck is empty. Starting a new round.")
                    return

                if card in [2, 3, 4, 5, 6, 7, 8, 9, 10]:
                    add = card

                elif card in ["J", "Q", "K"]:
                    add = 10

                elif card == "A":
                    add = 11
                    dealer_ace += 1

                dealer_score += add
                twen1_list.remove(card)

                while dealer_score > 21 and dealer_ace > 0:
                    dealer_score -= 10
                    dealer_ace -= 1

                print(f"Dealer drew: {card}")
                print(f"Dealer Total: {dealer_score}")

            if dealer_score >= 17:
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
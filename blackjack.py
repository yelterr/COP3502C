class P1Random: # I can't put this in a different python file since I can only upload 1 file
    def __init__(self):
        self._next = 0
        self._MULTIPLIER = 1103515245
        self._DIVISOR = 65536
        self._ADDEND = 12345
    def next_short(self, limit = 2**15-1):
        self._next = (self._next * self._MULTIPLIER + self._ADDEND) % 2**64
        if self._next > 2**63-1:
            self._next -= 2**64
        # using (next // DIVISOR) results in incorrect value for negative numbers
        value = int(self._next / self._DIVISOR) % 2**64
        if value > 2**63-1:
            value -= 2**64
        if value < 0:
            value = value % limit - limit
        else:
            value = value % limit
        return abs(value)
    def next_int(self, limit = 2**31-1):
        val = self.next_short() << 16
        val %= 2**32
        if val > 2**31-1:
            val -= 2**32
        return (val | self.next_short()) % limit


rng = P1Random()
face_cards = {1 : "ACE", 11 : "JACK", 12 : "QUEEN", 13 : "KING"}
keep_playing = True
game = 0
wins = 0
ties = 0
def rand_card(): # Chooses a random card number
    return rng.next_int(13) + 1

def rand_deal(): # Chooses a random hand for the dealer
    return rng.next_int(11) + 16

def hit(hand): # Serves to add a card to the user's hand
    next_card = rand_card()

    if next_card in face_cards: # If the card is a face card, add 10 to the hand and print the face
        print("\nYour card is a " + face_cards[next_card] + "!")
        if next_card == 1:
            hand += 1
        else:
            hand += 10
    else: # If the card isn't a face card, add the value of the card and print the number
        print("\nYour card is a " + str(next_card) + "!")
        hand += next_card
    print("Your hand is: " + str(hand) + "\n")
    return hand

def test_hand(hand, dealer_hand): # 0 == Loss, 1 == Win, 2 == Tie, 3 == Continue. This serves to test the hand for a loss or a win.
    if not(dealer_hand): # If the dealer's hand hasn't been chosen yet (meaning the turn was a hit), I check if the user's hand broke 21, is 21, or is still below.
        if hand < 21:
            return 3
        elif hand > 21:
            print("You exceeded 21! You lose.\n")
            return 0
        elif hand == 21:
            print("BLACKJACK! You win!\n")
            return 1
    elif dealer_hand: # If the dealer's hand HAS been chose (the user holds), then I test the hand against the dealers hand to determine a winner.
        if dealer_hand > 21:
            print("You win!\n")
            return 1
        elif hand == dealer_hand:
            print("It's a tie! No one wins!\n")
            return 2
        elif hand > dealer_hand:
            print("You win!\n")
            return 1
        elif hand < dealer_hand:
            print("Dealer wins!\n")
            return 0

def stats(games, ties): # Displays statistics of the games that the user has played.
    print("\nNumber of Player wins: " + str(wins))
    print("Number of Dealer wins: " + str(games - wins - ties))
    print("Number of tie games: " + str(ties))
    print("Total # of games played is: " + str(games))
    try: # If the user tries to do statistics before any game has been played, this catches the divide by 0 error.
        print("Percentage of Player wins: " + str(100 * wins / games) + "%\n")
    except:
        print("Percentage of Player wins: 0%\n")

while keep_playing == True: # So I can break out of the program easily, keep_playing can be set to False.
    print("START GAME #" + str(game + 1)) # It is game + 1 since the math on stats() function is easier if I start counting the games from 0, hence the game + 1.
    hand = 0
    dealer_hand = 0

    hand = hit(hand)

    while True: # Keeps looping until the user does something to break out of the loop (hold, win, lose, exit, etc)
        print("1. Get another card")
        print("2. Hold hand")
        print("3. Print statistics")
        print("4. Exit\n")

        choice = int(input("Choose an option: "))
        if not(1 <= choice <= 4): # Catches any integers outside of 1-4.
            print("\nInvalid input!")
            print("Please enter an integer value between 1 and 4.\n")
            continue

        if choice == 1: # When the user hits, add a random card, test the hand, and update the records.
            hand = hit(hand)
            result = test_hand(hand, dealer_hand)

            if result == 0: # Updates the records (amt of ties, wins)
                break
            elif result == 1:
                wins += 1
                break
            elif result == 2:
                ties += 1
                break
            else:
                continue

        elif choice == 2: # When the user holds, choose the dealer's hand, display it with the user's hand, compare the two, and determine a winner.
            dealer_hand = rand_deal()
            print("\nDealer's hand: " + str(dealer_hand))
            print("Your hand is: " + str(hand) + "\n")
            result = test_hand(hand, dealer_hand)

            if result == 0: # Updates the amt of ties, wins
                break
            elif result == 1:
                wins += 1
                break
            elif result == 2:
                ties += 1
                break
            else:
                continue

        elif choice == 3: # Show stats if stats is chosen.
            stats(game, ties)

        elif choice == 4: #
            keep_playing = False
            break


    game += 1
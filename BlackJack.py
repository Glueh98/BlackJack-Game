import random

suits = ("Hearts", "Diamonds", "Spades", "Clubs")
ranks = ("Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Jack",
         "Queen", "King", "Ace")
values = {"Two":2, "Three":3, "Four":4, "Five":5, "Six":6, "Seven":7, "Eight":8, "Nine":9, "Ten":10,
          "Jack":10, "Queen":10, "King":10, "Ace":11}

Playing = True

#class Card
class Card:
    def __init__(self,suit,rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return self.rank + ' of ' + self.suit

#Deck class
class Deck:
    def __init__(self):
        self.deck = []
        for suit in suits:
            for rank in ranks:
                self.deck.append(Card(suit,rank))

    def __str__(self):
        deck_comp = ' '
        for card in self.deck:
            deck_comp += "\n" + card.__str__()
        return 'The Deck has: '+deck_comp

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self):
        single_card = self.deck.pop()
        return single_card


#class Hand
class Hand:
    def __init__(self):
        self.cards = []
        self.value = 0
        self.aces = 0

    def add_card(self,card):
        #from Deck.deal() --> single_card(suit,rank)
        self.cards.append(card)
        self.value += values[card.rank]

        if card.rank == "Ace":
            self.aces += 1

    def adjust_for_ace(self):
        #If total value > 21, and I still have an Ace,
        # Then change my Ace to be a 1, instead of an 11
        while self.value > 21 and self.aces:
            self.value -= 10
            self.aces -= 1


#class Chips
class Chips:
    def __init__(self,total = 100):
        self.total = total
        self.bet = 0

    def win_bet(self):
        self.total += self.bet

    def lose_bet(self):
        self.total -= self.bet

# total = 100 << this can be set to a default value like this <<
# OR supplied by a user input - for example:
# def __init__ (self, total)
#       self.total = 150

######################################

### function for taking bets ###
def take_bet(chips):
    while True:
        try:
            chips.bet = int(input("How many chips would you like to bet? "))
        except:
            print("Sorry, please provide an integer")
        else:
            if chips.bet > chips.total:
                print("Sorry, you do not have enough chips! you have: {}".format(chips.total))
            else:
                break

### function for taking hits ###
def hit(deck, hand):
    single_card = deck.deal()
    hand.add_card(single_card)
    hand.adjust_for_ace()


### function prompting the player to hit or stand ###
def hit_or_stand(deck,hand):
    global playing

    while True:
        x = input('Hit or Stand? Enter h or s ')

        if x[0].lower == 'h':
            hit(deck,hand)
        elif x[0].lower == 's':
            print("Player stands, Dealer's Turn")
            playing = False

        else:
            print("Sorry, I did not understand that, please enter h or s only! ")
            continue
        break


### functions to display cards ###
def show_some(player,dealer):
    # show only ONE of the dealer's cards
    print("\n Dealer's Hand: ")
    print("First card Hidden! ")
    print(dealer.cards[1])

    #show all (2 cards) of the player's hand/cards
    print("\n Player's Hand: ")
    for card in player.cards:
        print(card)

def show_all(player, dealer):

    #show all the dealer's cards
    print("\n Dealer's Hand: ")
    for card in dealer.cards:
        print(card)

    # calculate and display value (z.B. J+K = 20)
    print(f"Value of Dealer's hand is: {dealer.value}")

    #show all the player's cards
    print("\n Player's Hand: ",*player.cards, sep="\n")

    #calculate and display value
    print("Value of Player's Hand is: {}".format(player.value))


### functions to handle end of game scenarios ###
def player_busts (player, dealer, chips):
    print("BUST PLAYER! ")
    chips.lose_bet()

def player_wins(player, dealer, chips):
    print("PLAYER WINS! ")
    chips.win_bet()

def dealer_busts(player, dealer, chips):
    print("PLAYER WINS! DEALER BUSTED! ")
    chips.win_bet()

def dealer_wins(player, dealer, chips):
    print("DEALER WINS!")
    chips.lose_bet()

def push(player, dealer):
    print("DEALER and PLAYER TIE! PUSH! ")


##### FINAL GAMEPLAY SCRIPT #####

while True:
    #print an opening statement
    print("WELCOME TO BLACKJACK! ")

    #create and shuffle the deck, deal two cards to each player
    deck = Deck()
    deck.shuffle()

    player_hand = Hand()
    player_hand.add_card(deck.deal())
    player_hand.add_card(deck.deal())

    dealer_hand = Hand()
    dealer_hand.add_card(deck.deal())
    dealer_hand.add_card(deck.deal())

    #Set up the player's chips
    player_chips = Chips()

    #show cards (but keep one dealer card hidden)
    show_some(player_hand, dealer_hand)

    while Playing:
        #prompt for player to hit or stand
        hit_or_stand(deck, player_hand)

        #show some cards
        show_some(player_hand, dealer_hand)

        #if player's hand exceeds 21, run player_busts() and break out of Loop
        if player_hand.value > 21:
            player_busts(player_hand, dealer_hand, player_chips)
            break


    #if player hasn't busted, play dealer's hand until dealer reaches 17
    if player_hand.value <= 21:
        while dealer_hand.value < player_hand.value:
            hit(deck, dealer_hand)

        #show all cards
        show_all(player_hand, dealer_hand)

        #run different winning scenarios
        if dealer_hand.value > 21:
            dealer_busts(player_hand, dealer_hand, player_chips)

        elif dealer_hand.value > player_hand.value:
            dealer_wins(player_hand, dealer_hand, player_chips)

        elif dealer_hand.value < player_hand.value:
            player_wins(player_hand, dealer_hand, player_chips)

        else:
            push(player_hand, dealer_hand)

        #inform player of their chips total
        print("\n Player total chips are at: {}".format(player_chips.total))

        #ask to play again
        new_game = input("Would you like to play another Hand? y/n")
        if new_game[0].lower == 'y':
            playing = True
            continue
        else:
            print("Thank you for Playing!")
            break





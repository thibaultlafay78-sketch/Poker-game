import random

def shuffle():
    suits = ["diamonds", "clubs", "hearts", "spades"]
    values = range(2, 15)
	# 11 = Jack, 12=Queen, 13=King, 14 = Ace
    deck=[]

    for suit in suits:
        for value in values:
            deck.append(f'{value}_of_{suit}')

    random.shuffle(deck)
    return deck


def deal_card(deck):
    assert len(deck)>0, "No more cards to deal"
    return deck.pop()



best_hands={1: "High Card", 2: "One Pair", 3: "Two Pair", 4: "Three of a Kind", 5: "Straight", 6: "Flush", 7: "Full House", 8: "Four of a Kind", 9: "Straight Flush", 10: "Royal Flush"}

def split(card):
    value, suit = card.split("_of_")
    return int(value), suit

def hand_rank(hand:list):
    #rank the hand as a tuple (category, tiebreaker1, tiebreaker2)
    values=[split(card)[0] for card in hand]
    suits=[split(card)[1] for card in hand]
    for i in range(len(suits)):
        if suits[i]!=suits[0]:
            is_flush=False
    else:
        is_flush=True


def best_hand(player_cards:list, community_cards:list):
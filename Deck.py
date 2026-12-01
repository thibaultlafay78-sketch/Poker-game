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


    
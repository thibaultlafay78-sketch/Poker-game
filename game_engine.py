import random
import Deck
from dataclasses import dataclass, field
import random_strategy

#joueurs
@dataclass
class Player:
    name: str
    strategy: str = "random"
    stack: int
    historique: list = field(default_factory=list)
@dataclass
class InHandStatus:
    player: Player
    position: int
    current_bet: int = 0
    total_bet: int = 0
    has_acted: bool = False
    private_cards: list = field(default_factory=list)
    IsFolded: bool = False
    IsAllIn: bool = False



def start_game(player_number:int,player_stack:list,stakes:list):
#create game information and verifies inputs
    assert player_number>=2, "not enough players"
    assert player_number<=10, "too much players"
    assert len(player_stack)==player_number
    for i in range(player_number):
        assert player_stack[i]>stakes[1], "player"+str(i)+ "doesn't have enough money"
    for i in range(2):
        assert stakes[i]>0,"stakes must be positive"

    player_info=[Player(name=f"Player {i}", stack=player_stack[i]) for i in range(player_number)]
    button=random.randint(0,player_number-1)
        


def start_hand(player_info:list, stakes:list, button:int,):
    deck=Deck.shuffle()
    InHandPlayers=[InHandStatus(player=player_info[i], position=i) for i in range(len(player_info)) if player_info[i].stack>0]
    player_cards={"player"+str(i):[] for i in range(len(player_info))}
    for _ in range(2):
        for i in range(len(player_info)):
            InHandPlayers[(button + i+1) % len(player_info)].private_cards.append(Deck.deal_card(deck))
    InHandPlayers[(button+1)%len(player_info)].current_bet=stakes[0]//2
    InHandPlayers[(button+2)%len(player_info)].current_bet=stakes[0]
    InHandPlayers[(button+1)%len(player_info)].total_bet=stakes[0]//2
    InHandPlayers[(button+2)%len(player_info)].total_bet=stakes[0]
    InHandPlayers[(button+1)%len(player_info)].player.stack-=stakes[0]//2
    InHandPlayers[(button+2)%len(player_info)].player.stack-=stakes[0]

def betting_round(InHandPlayers:list, stakes:list, button:int):
    current_player=(button+3)%len(InHandPlayers)
    current_bet=max([player.current_bet for player in InHandPlayers])
    while InHandPlayers[current_player].has_acted==False:
        #action(InHandPlayers[current_player].player.strategy): à définir
        action = random_strategy.choose_action(InHandPlayers[current_player].player, InHandPlayers, current_bet)
        InHandPlayers[current_player].has_acted=True
        current_bet=max(current_bet, InHandPlayers[current_player].current_bet)

def fold(InHandPlayers:list, player_index:int):
    InHandPlayers[player_index].IsFolded=True
    InHandPlayers[player_index].has_acted=True

def call(InHandPlayers:list, player_index:int, current_bet:int):
    bet_to_call=current_bet-InHandPlayers[player_index].current_bet
    if InHandPlayers[player_index].player.stack>bet_to_call:
        InHandPlayers[player_index].player.stack-=bet_to_call
        InHandPlayers[player_index].current_bet+=bet_to_call
        InHandPlayers[player_index].total_bet+=bet_to_call
    else:
        InHandPlayers[player_index].total_bet+=InHandPlayers[player_index].player.stack
        InHandPlayers[player_index].current_bet+=InHandPlayers[player_index].player.stack
        InHandPlayers[player_index].player.stack=0
        InHandPlayers[player_index].IsAllIn=True

def raise_bet(InHandPlayers:list, player_index:int, raise_amount:int, current_bet:int):
    bet_to_call=current_bet-InHandPlayers[player_index].current_bet
    total_bet=bet_to_call+raise_amount
    if InHandPlayers[player_index].player.stack>total_bet:
        InHandPlayers[player_index].player.stack-=total_bet
        InHandPlayers[player_index].current_bet+=total_bet
        InHandPlayers[player_index].total_bet+=total_bet
    else:
        InHandPlayers[player_index].total_bet+=InHandPlayers[player_index].player.stack
        InHandPlayers[player_index].current_bet+=InHandPlayers[player_index].player.stack
        InHandPlayers[player_index].player.stack=0
        InHandPlayers[player_index].IsAllIn=True

def check(InHandPlayers:list, player_index:int):
    InHandPlayers[player_index].has_acted=True





    
    
    
    


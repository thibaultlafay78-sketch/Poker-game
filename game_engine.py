import random
import Deck
import random_strategy
import actions
from models import Player, InHandStatus, OpponentView, PlayerView, GameState

#joueurs


def build_view(InHandPlayers:list, player_index:int, current_bet:int) -> PlayerView:
    #only exposes what the player is allowed to see: his own cards + public info on opponents
    me=InHandPlayers[player_index]
    opponents=tuple(
        OpponentView(
            position=p.position,
            stack=p.player.stack,
            current_bet=p.current_bet,
            total_bet=p.total_bet,
            has_acted=p.has_acted,
            IsFolded=p.IsFolded,
            IsAllIn=p.IsAllIn,
        )
        for i, p in enumerate(InHandPlayers) if i!=player_index
    )
    return PlayerView(
        private_cards=tuple(me.private_cards),
        position=me.position,
        stack=me.player.stack,
        current_bet=me.current_bet,
        total_bet=me.total_bet,
        table_current_bet=current_bet,
        opponents=opponents,
    )

def start_game(player_number:int,player_stack:list,stakes:list):
#create game information and verifies inputs
    assert player_number>=2, "not enough players"
    assert player_number<=10, "too much players"
    assert len(player_stack)==player_number
    for i in range(player_number):
        assert player_stack[i]>stakes[1], "player "+str(i)+" doesn't have enough money"
    for i in range(2):
        assert stakes[i]>0,"stakes must be positive"

    player_info=[Player(name=f"Player {i}", stack=player_stack[i]) for i in range(player_number)]
    button=random.randint(0,player_number-1)
    Game=GameState(players=player_info, button=button, stakes=stakes)
    return Game


def button_index(InHandPlayers:list, Game:GameState) -> int:
    for i, p in enumerate(InHandPlayers):
        if p.position>=Game.button:
            return i
    return 0


def blind_indexes(InHandPlayers:list, Game:GameState):
    n=len(InHandPlayers)
    btn=button_index(InHandPlayers, Game)
    if n==2:
        return btn, (btn+1)%n
    return (btn+1)%n, (btn+2)%n


def post_blind(p:InHandStatus, amount:int):
    amount=min(amount, p.player.stack)
    p.player.stack-=amount
    p.current_bet+=amount
    p.total_bet+=amount
    if p.player.stack==0:
        p.IsAllIn=True


def start_hand(player_info:list, Game:GameState):
    Game.deck=Deck.shuffle()
    Game.community_cards=[]
    Game.state="pre-flop"
    InHandPlayers=[InHandStatus(player=player_info[i], position=i) for i in range(len(player_info)) if player_info[i].stack>0]
    n=len(InHandPlayers)
    btn=button_index(InHandPlayers, Game)
    for _ in range(2):
        for i in range(n):
            InHandPlayers[(btn+i+1)%n].private_cards.append(Deck.deal_card(Game.deck))
    sb, bb=blind_indexes(InHandPlayers, Game)
    post_blind(InHandPlayers[sb], Game.stakes[0])
    post_blind(InHandPlayers[bb], Game.stakes[1])
    return InHandPlayers


def betting_round(InHandPlayers:list, Game:GameState):
    n=len(InHandPlayers)
    sb, bb=blind_indexes(InHandPlayers, Game)
    if Game.state=="pre-flop":
        current_player=(bb+1)%n   #first player after the big blind
    else:
        current_player=sb if n>2 else bb   #first player after the button
    current_bet=max([player.current_bet for player in InHandPlayers])

    def needs_to_act(p):
        return not p.IsFolded and not p.IsAllIn and (not p.has_acted or p.current_bet<current_bet)

    while sum(not p.IsFolded for p in InHandPlayers)>1 and any(needs_to_act(p) for p in InHandPlayers):
        if needs_to_act(InHandPlayers[current_player]):
            view=build_view(InHandPlayers, current_player, current_bet)
            action = random_strategy.choose_action(view)
            if action=="fold":
                actions.fold(InHandPlayers, current_player)
            elif action=="call":
                actions.call(InHandPlayers, current_player, current_bet)
            elif action=="raise":
                raise_amount=Game.stakes[0] if Game.state=="pre-flop" else Game.stakes[1] #limited Texas Hold'em
                actions.raise_bet(InHandPlayers, current_player, raise_amount, current_bet)
            elif action=="check":
                actions.check(InHandPlayers, current_player)
            InHandPlayers[current_player].has_acted=True
            current_bet=max(current_bet, InHandPlayers[current_player].current_bet)
        current_player=(current_player+1)%n

def change_state_of_game(InHandPlayers:list, Game:GameState):
    #change the state of the game after a betting round
    for player in InHandPlayers:
        Game.pot+=player.current_bet
        player.has_acted=False
        player.current_bet=0
    if Game.state=="pre-flop":
        #deal 3 community cards
        Game.community_cards=[Deck.deal_card(Game.deck) for _ in range(3)]
        Game.state="flop"
    elif Game.state=="flop":
        #deal 1 community card
        Game.community_cards.append(Deck.deal_card(Game.deck))
        Game.state="turn"
    elif Game.state=="turn":
        #deal 1 community card
        Game.community_cards.append(Deck.deal_card(Game.deck))
        Game.state="river"
    elif Game.state=="river":
        Game.state="showdown"


def main():
    player_number=4
    player_stack=[1000, 1000, 1000, 1000]
    stakes=[10, 20]
    max_hands=1000
    Game=start_game(player_number, player_stack, stakes)
    hand_count=0
    while hand_count<max_hands and sum(p.player.stack>0 for p in Game.players)>1:
        InHandPlayers=start_hand(Game.players, Game)
        while sum(p.player.stack>0 for p in Game.players)>1:
            betting_round(InHandPlayers, Game)
            change_state_of_game(InHandPlayers, Game)
            if Game.state=="showdown":
                break
        hand_count+=1
        Game.pot=0
        Game.community_cards=[]
        Game.state="pre-flop"
        Game.button=(Game.button+1)%len(Game.players)
        Game.current_bet=0

        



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
    for i in range(len(InHandPlayers)):
        if InHandPlayers[i].has_acted==True and InHandPlayers[i].IsFolded==False and InHandPlayers[i].IsAllIn==False:
            InHandPlayers[i].has_acted=False

def check(InHandPlayers:list, player_index:int):
    InHandPlayers[player_index].has_acted=True





    
    
    
    


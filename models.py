from dataclasses import dataclass, field



@dataclass
class Player:
    name: str
    stack: int
    strategy: str = "random"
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
@dataclass(frozen=True)
class OpponentView:
    position: int
    stack: int
    current_bet: int
    total_bet: int
    has_acted: bool
    IsFolded: bool
    IsAllIn: bool
@dataclass(frozen=True)
class PlayerView:
    private_cards: tuple
    position: int
    stack: int
    current_bet: int
    total_bet: int
    table_current_bet: int
    opponents: tuple  # tuple de OpponentView


@dataclass
class GameState:
    players: list
    button: int
    stakes: list
    community_cards: list = field(default_factory=list)
    pot: int = 0
    current_bet: int = 0
    state: str = "pre-flop"
    deck: list = field(default_factory=list, repr=False)

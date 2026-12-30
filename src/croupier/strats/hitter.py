from croupier.strats.base import Action, Strategy
from croupier.models import Card, Hand

class HitterStrategy(Strategy):
    @property
    def name(self) -> str:
        return "Hitter"

    def decide(self, player_hand: Hand, dealer_upcard: Card | None = None) -> Action:
        return Action.HIT;
from typing import Set, Tuple
from src.models.board import Board

class Player:
    """Representa um participante do jogo (Humano ou CPU)."""
    def __init__(self, name: str):
        self.name = name
        self.board = Board()
        self.shots_fired: Set[Tuple[int, int]] = set()

    def has_lost(self) -> bool:
        """Verifica se o jogador perdeu todos os navios."""
        return self.board.all_ships_sunk()

from typing import List, Tuple, Optional
from src.models.constants import GRID_SIZE, WATER, SHIP, HIT, MISS
from src.models.ship import Ship

class Board:
    """Gerencia a matriz 10x10 e as regras de posicionamento/tiros."""
    def __init__(self):
        self.grid = [[WATER for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.ships: List[Ship] = []

    def is_valid_placement(self, ship: Ship, row: int, col: int, direction: str) -> bool:
        """Verifica se o navio cabe nos limites e não colide com outros."""
        for i in range(ship.size):
            r, c = (row, col + i) if direction.upper() == 'H' else (row + i, col)
            if r >= GRID_SIZE or c >= GRID_SIZE or r < 0 or c < 0:
                return False
            if self.grid[r][c] != WATER:
                return False
        return True

    def place_ship(self, ship: Ship, row: int, col: int, direction: str) -> bool:
        """Posiciona o navio definitivamente no grid."""
        if not self.is_valid_placement(ship, row, col, direction):
            return False

        ship_coords = []
        for i in range(ship.size):
            r, c = (row, col + i) if direction.upper() == 'H' else (row + i, col)
            self.grid[r][c] = SHIP
            ship_coords.append((r, c))
        
        ship.coordinates = ship_coords
        self.ships.append(ship)
        return True

    def receive_shot(self, row: int, col: int) -> Tuple[str, Optional[str]]:
        """Processa um tiro em (row, col) e retorna o resultado e nome do navio se afundado."""
        cell = self.grid[row][col]
        
        if cell == SHIP:
            self.grid[row][col] = HIT
            for ship in self.ships:
                if (row, col) in ship.coordinates:
                    ship.add_hit()
                    return "HIT", (ship.name if ship.is_sunk() else None)
        elif cell == WATER:
            self.grid[row][col] = MISS
            return "MISS", None
        
        return "ALREADY_SHOT", None

    def all_ships_sunk(self) -> bool:
        """Retorna True se toda a frota do tabuleiro foi destruída."""
        return all(ship.is_sunk() for ship in self.ships)

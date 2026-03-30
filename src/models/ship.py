from typing import List, Tuple

class Ship:
    """Representa um navio individual com seu estado."""
    def __init__(self, name: str, size: int):
        self.name = name
        self.size = size
        self.coordinates: List[Tuple[int, int]] = []
        self.hits: int = 0

    def is_sunk(self) -> bool:
        """Verifica se todas as partes do navio foram atingidas."""
        return self.hits >= self.size

    def add_hit(self):
        """Incrementa o contador de danos."""
        self.hits += 1

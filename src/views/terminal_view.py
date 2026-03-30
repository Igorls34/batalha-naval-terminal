import os
import re
from typing import List, Tuple, Optional
from src.models.constants import (
    GRID_SIZE, LETTERS, WATER, SHIP, HIT, MISS,
    COLOR_CYAN, COLOR_RESET, COLOR_BOLD, COLOR_WHITE, COLOR_RED, COLOR_YELLOW
)

class TerminalView:
    """Interface sem bordas, focada em alinhamento perfeito de coordenadas e mar."""

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_banner(self):
        self.clear_screen()
        print(f"{COLOR_CYAN}{COLOR_BOLD}")
        print("    " + "═" * 50)
        print("      🚢  BATALHA NAVAL - ESTRATÉGIA NO TERMINAL")
        print("    " + "═" * 50)
        print(f"{COLOR_RESET}")

    def show_message(self, message: str, color: str = COLOR_WHITE):
        print(f"{color}{message}{COLOR_RESET}")

    def get_input(self, prompt: str) -> str:
        return input(f"{COLOR_BOLD}{COLOR_WHITE}> {prompt}{COLOR_RESET}")

    def wait_for_enter(self, message: str = "\nPressione [ENTER] para continuar..."):
        input(f"{COLOR_YELLOW}{message}{COLOR_RESET}")

    def _get_visible_len(self, s: str) -> int:
        """Calcula o comprimento visível ignorando códigos ANSI."""
        ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        return len(ansi_escape.sub('', s))

    def _pad_line(self, s: str, width: int) -> str:
        """Adiciona espaços até atingir a largura visível desejada."""
        return s + " " * (width - self._get_visible_len(s))

    def _generate_board_lines(self, grid: List[List[str]], hide_ships: bool) -> List[str]:
        """
        Gera as linhas de um tabuleiro sem bordas.
        Formato:
           1 2 3 4 5 6 7 8 9 10
        A  ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
        """
        lines = []
        # Cabeçalho de números (espaço inicial para alinhar com as letras A-J)
        # O '1' deve ficar em cima do primeiro símbolo '~'
        lines.append("   1 2 3 4 5 6 7 8 9 10")
        
        for i in range(GRID_SIZE):
            row_str = ""
            for cell in grid[i]:
                val = WATER if (hide_ships and cell == SHIP) else cell
                row_str += val + " "
            
            # Linha: "A  ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ "
            lines.append(f"{LETTERS[i]}  {row_str}")
            
        return lines

    def display_boards(self, player_grid: List[List[str]], cpu_grid: List[List[str]]):
        self.clear_screen()
        
        # Títulos centralizados (distância fixa)
        print(f"\n   {COLOR_RED}COMPUTADOR{COLOR_RESET}               {COLOR_CYAN}JOGADOR{COLOR_RESET}")
        
        # Gerar componentes de cada tabuleiro
        cpu_lines = self._generate_board_lines(cpu_grid, hide_ships=True)
        plr_lines = self._generate_board_lines(player_grid, hide_ships=False)
        
        # Gap e Largura para alinhamento horizontal
        # Cada linha do board tem cerca de 23 caracteres visíveis
        VISIBLE_WIDTH = 25 
        GAP = " " * 8
        
        for cpu_line, plr_line in zip(cpu_lines, plr_lines):
            # Padding inteligente para que o tabuleiro da direita não entorte
            padded_cpu = self._pad_line(cpu_line, VISIBLE_WIDTH)
            print(f"{padded_cpu}{GAP}{plr_line}")
        
        # Legenda
        legend = f"{WATER} Água | {SHIP} Navio | {HIT} Acerto | {MISS} Erro"
        print(f"\n {COLOR_BOLD}Legenda:{COLOR_RESET} {legend}")

    def parse_coordinates(self, coord_str: str) -> Optional[Tuple[int, int]]:
        coord_str = coord_str.strip().upper()
        if not (2 <= len(coord_str) <= 3): return None
        row_char = coord_str[0]
        if row_char not in LETTERS: return None
        try:
            col = int(coord_str[1:]) - 1
            if not (0 <= col < GRID_SIZE): return None
        except ValueError: return None
        return LETTERS.index(row_char), col

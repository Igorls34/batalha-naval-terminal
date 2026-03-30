import string

# Cores ANSI para o Terminal
COLOR_RESET = "\033[0m"
COLOR_BLUE = "\033[34m"     # Água
COLOR_CYAN = "\033[36m"     # Bordas
COLOR_GREEN = "\033[32m"    # Navios do Jogador
COLOR_RED = "\033[31m"      # Acertos (Hit)
COLOR_YELLOW = "\033[33m"   # Erros (Miss)
COLOR_WHITE = "\033[37m"    # Texto Neutro
COLOR_BOLD = "\033[1m"      # Destaque

GRID_SIZE = 10
LETTERS = string.ascii_uppercase[:GRID_SIZE]

FLEET_COMPOSITION = [
    ("Porta-aviões", 5),
    ("Encouraçado", 4),
    ("Cruzador", 3),
    ("Cruzador", 3),
    ("Submarino", 2),
    ("Submarino", 2),
    ("Submarino", 2)
]

# Símbolos do Tabuleiro Estilizados
WATER = f"{COLOR_BLUE}~{COLOR_RESET}"
SHIP = f"{COLOR_GREEN}N{COLOR_RESET}"
HIT = f"{COLOR_RED}X{COLOR_RESET}"
MISS = f"{COLOR_YELLOW}O{COLOR_RESET}"

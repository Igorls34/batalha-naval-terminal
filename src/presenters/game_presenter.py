import random
from typing import Optional, Tuple
from src.models.player import Player
from src.models.ship import Ship
from src.models.constants import FLEET_COMPOSITION, GRID_SIZE, LETTERS
from src.views.terminal_view import TerminalView

class GamePresenter:
    """Orquestrador (Presenter) que controla o fluxo do jogo."""

    def __init__(self, view: TerminalView):
        self.view = view
        self.player = Player("Jogador")
        self.cpu = Player("Computador")

    def run(self):
        """Inicia e mantém o ciclo principal do jogo."""
        self.setup_game()
        
        while not self.player.has_lost() and not self.cpu.has_lost():
            self._update_display()
            self._handle_player_turn()
            if self.cpu.has_lost(): break
            self._handle_cpu_turn()
            self.view.wait_for_enter()

        self._conclude_game()

    def setup_game(self):
        """Prepara o jogo com o posicionamento dos navios."""
        self.view.show_banner()
        choice = self.view.get_input("\nDeseja posicionar seus navios (M)anualmente ou (A)leatoriamente? ").upper()
        
        if choice == 'M':
            self._manual_placement()
        else:
            self._random_placement(self.player)
            
        self._random_placement(self.cpu)

    def _update_display(self):
        """Atualiza a view com o estado atual dos tabuleiros."""
        self.view.display_boards(self.player.board.grid, self.cpu.board.grid)

    def _random_placement(self, player: Player):
        """Posiciona navios aleatoriamente para qualquer jogador."""
        for name, size in FLEET_COMPOSITION:
            placed = False
            while not placed:
                row = random.randint(0, GRID_SIZE - 1)
                col = random.randint(0, GRID_SIZE - 1)
                direction = random.choice(['H', 'V'])
                placed = player.board.place_ship(Ship(name, size), row, col, direction)

    def _manual_placement(self):
        """Gerencia o posicionamento manual do jogador humano."""
        for name, size in FLEET_COMPOSITION:
            placed = False
            while not placed:
                self._update_display()
                self.view.show_message(f"\nPosicionando: {name} (Tamanho: {size})")
                coord = self.view.get_input("Digite a coordenada inicial (Ex: A1): ")
                parsed = self.view.parse_coordinates(coord)
                
                if not parsed:
                    self.view.wait_for_enter("Coordenada inválida! Tente novamente.")
                    continue
                
                direction = self.view.get_input("Direção (H para Horizontal, V para Vertical): ").upper()
                if direction not in ['H', 'V']:
                    self.view.wait_for_enter("Direção inválida! Use H ou V.")
                    continue
                
                row, col = parsed
                if not self.player.board.place_ship(Ship(name, size), row, col, direction):
                    self.view.wait_for_enter("Posição inválida ou ocupada!")
                else:
                    placed = True

    def _handle_player_turn(self):
        """Processa a jogada do usuário."""
        valid_shot = False
        while not valid_shot:
            coord = self.view.get_input("\nSua vez! Coordenada do tiro (Ex: B5): ")
            parsed = self.view.parse_coordinates(coord)
            
            if not parsed:
                self.view.show_message("Formato inválido! Tente A1 até J10.")
                continue
            
            row, col = parsed
            if (row, col) in self.player.shots_fired:
                self.view.show_message("Você já atirou aí!")
                continue
                
            self.player.shots_fired.add((row, col))
            result, sunk_name = self.cpu.board.receive_shot(row, col)
            self._process_shot_result("Você", result, sunk_name)
            valid_shot = True

    def _handle_cpu_turn(self):
        """Lógica simples da IA para atirar sem repetir."""
        valid_shot = False
        while not valid_shot:
            row = random.randint(0, GRID_SIZE - 1)
            col = random.randint(0, GRID_SIZE - 1)
            
            if (row, col) not in self.cpu.shots_fired:
                self.cpu.shots_fired.add((row, col))
                self.view.show_message(f"\nComputador atira em {LETTERS[row]}{col+1}...")
                result, sunk_name = self.player.board.receive_shot(row, col)
                self._process_shot_result("Computador", result, sunk_name)
                valid_shot = True

    def _process_shot_result(self, attacker: str, result: str, sunk_name: Optional[str]):
        """Informa à view o resultado de um tiro."""
        if result == "HIT":
            self.view.show_message(f"{attacker} ACERTOU um navio!")
            if sunk_name:
                self.view.show_message(f"{attacker} AFUNDOU o {sunk_name}!")
        else:
            self.view.show_message(f"{attacker} errou o tiro (Água).")

    def _conclude_game(self):
        """Finaliza a partida e exibe o vencedor."""
        self._update_display()
        if self.cpu.has_lost():
            self.view.show_message("\n🏆 VITÓRIA! Você afundou toda a frota inimiga!")
        else:
            self.view.show_message("\n💀 DERROTA! O computador venceu a batalha.")
        self.view.show_message("Obrigado por jogar!")

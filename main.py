from src.views.terminal_view import TerminalView
from src.presenters.game_presenter import GamePresenter

def main():
    """Ponto de entrada do sistema."""
    view = TerminalView()
    presenter = GamePresenter(view)
    
    try:
        presenter.run()
    except KeyboardInterrupt:
        print("\n\nJogo encerrado. Até mais!")

if __name__ == "__main__":
    main()

# main.py — точка входа в программу
from game import Game


def main():
    """Создаёт объект игры и запускает главный цикл."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()

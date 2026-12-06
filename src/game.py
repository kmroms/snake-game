# game.py — класс Game: инициализация окна и главный цикл
import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, SNAKE_SPEED, BLACK, RED
from food import generate_random_food_position


class Game:
    """Базовый класс игры. Отвечает за создание окна Pygame,
    запуск главного цикла обработки событий и генерацию позиции еды."""

    def __init__(self):
        # Инициализация библиотеки Pygame
        pygame.init()

        # Создание окна фиксированного размера
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")

        # Таймер для ограничения частоты кадров
        self.clock = pygame.time.Clock()

        # Флаг работы игрового цикла
        self.running = False

        # Генерация случайной позиции еды при инициализации
        self.food_position = generate_random_food_position()
        # Вывод координат в консоль для проверки работы генератора
        print(f"[Game] Сгенерирована позиция еды: {self.food_position}")

    def run(self):
        """Главный цикл игры. Обрабатывает события, обновляет экран,
        ограничивает частоту кадров до SNAKE_SPEED."""
        self.running = True

        while self.running:
            # Обработка событий очереди Pygame
            for event in pygame.event.get():
                # Закрытие окна по кнопке "X"
                if event.type == pygame.QUIT:
                    self.running = False

            # Очистка экрана чёрным цветом
            self.screen.fill(BLACK)

            # Отрисовка еды (красный квадрат 20×20)
            food_rect = pygame.Rect(
                self.food_position[0],
                self.food_position[1],
                20,
                20,
            )
            pygame.draw.rect(self.screen, RED, food_rect)

            # Обновление экрана
            pygame.display.flip()

            # Задержка до следующего кадра
            self.clock.tick(SNAKE_SPEED)

        # Завершение работы Pygame
        pygame.quit()

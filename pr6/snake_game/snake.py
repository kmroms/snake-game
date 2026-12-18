import pygame
import sys
import random

# config.py — настройки игры

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CELL_SIZE = 20
SNAKE_SPEED = 10

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)


# food.py — генерация позиции еды

def generate_random_food_position():
    max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
    food_x = random.randint(0, max_cols) * CELL_SIZE
    food_y = random.randint(0, max_rows) * CELL_SIZE
    return (food_x, food_y)


# snake.py — класс Snake

class Snake:
    """Змейка: тело, направление, движение, коллизии, отрисовка."""

    def __init__(self):
        # Начальное тело из 3-х сегментов (голова в точке 100, 100)
        self.body = [
            [100, 100],
            [100 - CELL_SIZE, 100],
            [100 - (2 * CELL_SIZE), 100]
        ]
        # Начальное направление: направо
        self.direction = [CELL_SIZE, 0]

    def change_direction(self, new_dir):
        """Меняет направление, запрещая разворот на 180°."""
        if new_dir[0] * -1 != self.direction[0] or new_dir[1] * -1 != self.direction[1]:
            self.direction = new_dir

    def move(self, grow=False):
        """Сдвигает змейку на шаг. При grow=True хвост не удаляется."""
        new_head = [
            self.body[0][0] + self.direction[0],
            self.body[0][1] + self.direction[1]
        ]
        self.body.insert(0, new_head)
        if not grow:
            self.body.pop()

    def check_collision(self, width, height):
        """True, если голова вышла за границы или врезалась в тело."""
        head = self.body[0]

        if head[0] < 0 or head[0] >= width or head[1] < 0 or head[1] >= height:
            return True

        if head in self.body[1:]:
            return True

        return False

    def draw(self, screen):
        """Отрисовка сегментов змейки зелёным."""
        for segment in self.body:
            rect = pygame.Rect(segment[0], segment[1], CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, GREEN, rect)


# game.py — класс Game 

class Game:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Змейка")
        self.clock = pygame.time.Clock()

        # Игровые объекты
        self.snake = Snake()
        self.food_pos = generate_random_food_position()
        self.score = 0
        # Шрифт для счёта
        self.font = pygame.font.SysFont("Arial", 24)

    def run(self):
        running = True

        while running:
            # 1. Обработка событий
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_UP, pygame.K_w]:
                        self.snake.change_direction([0, -CELL_SIZE])
                    elif event.key in [pygame.K_DOWN, pygame.K_s]:
                        self.snake.change_direction([0, CELL_SIZE])
                    elif event.key in [pygame.K_LEFT, pygame.K_a]:
                        self.snake.change_direction([-CELL_SIZE, 0])
                    elif event.key in [pygame.K_RIGHT, pygame.K_d]:
                        self.snake.change_direction([CELL_SIZE, 0])

            # 2. Логика движения и поедания еды
            next_head_x = self.snake.body[0][0] + self.snake.direction[0]
            next_head_y = self.snake.body[0][1] + self.snake.direction[1]

            grow_snake = False
            if [next_head_x, next_head_y] == list(self.food_pos):
                grow_snake = True
                self.score += 1
                self.food_pos = generate_random_food_position()
                while list(self.food_pos) in self.snake.body:
                    self.food_pos = generate_random_food_position()

            self.snake.move(grow=grow_snake)

            # 3. Проверка проигрыша
            if self.snake.check_collision(SCREEN_WIDTH, SCREEN_HEIGHT):
                print(f"Игра окончена! Вы набрали {self.score} очков.")
                running = False

            # 4. Отрисовка
            self.screen.fill(BLACK)

            food_rect = pygame.Rect(
                self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE
            )
            pygame.draw.rect(self.screen, RED, food_rect)

            self.snake.draw(self.screen)

            score_surface = self.font.render(f"Очки: {self.score}", True, WHITE)
            self.screen.blit(score_surface, (10, 10))

            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
        sys.exit()


# main.py — точка входа

def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
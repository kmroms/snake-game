# src/food.py — генерация случайной позиции еды на игровом поле
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE


def generate_random_food_position():
    """Генерирует случайную позицию для еды с учётом шага сетки.

    Возвращает кортеж (x, y) — координаты в пикселях,
    кратные размеру клетки CELL_SIZE, чтобы еда всегда
    располагалась ровно в одной из ячеек сетки.
    """
    # Максимальное количество ячеек по горизонтали и вертикали
    max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE

    # Случайный индекс ячейки, переведённый в пиксели
    food_x = random.randint(0, max_cols) * CELL_SIZE
    food_y = random.randint(0, max_rows) * CELL_SIZE

    return (food_x, food_y)

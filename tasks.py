import random
import itertools

def task1_cities_generator(cities, count=1_000_000):
    """Задание 1: Циклический генератор городов."""
    if not cities:
        raise ValueError("Список городов не может быть пустым")
    for i, city in enumerate(itertools.cycle(cities)):
        if i >= count:
            break
        yield city

def task2_tuples_generator(n, a, b):
    """Задание 2: Генератор случайных кортежей."""
    if n <= 0:
        raise ValueError("Длина кортежа n должна быть больше 0")
    if a > b:
        raise ValueError("Нижняя граница 'a' не может быть больше верхней 'b'")
    while True:
        yield tuple(random.randint(a, b) for _ in range(n))

def task2_generate_matrix(n, a, b, rows):
    """Формирование двумерной коллекции с помощью генератора списков."""
    gen = task2_tuples_generator(n, a, b)
    return [next(gen) for _ in range(rows)]

def task3_format_table(text, cols=3):
    """Задание 3: Формирование таблицы с использованием zip."""
    words = text.split()
    if not words:
        return []
    
    # Отбрасываем лишние слова, которые не помещаются в прямоугольную таблицу
    valid_count = (len(words) // cols) * cols
    valid_words = words[:valid_count]
    
    # Используем zip для группировки по столбцам
    iterators = [iter(valid_words)] * cols
    return list(zip(*iterators))
import multiprocessing as mp
import random


def _generate_chunk(params):
    """Генерирует chunk_size кортежей в отдельном процессе.
    """
    n, a, b, chunk_size = params
    # Каждый процесс использует свой seed для уникальности чисел
    random.seed()
    return [tuple(random.randint(a, b) for _ in range(n)) 
            for _ in range(chunk_size)]


class ParallelTupleGenerator:
    """Параллельный генератор кортежей.
    Разбивает задачу на chunk_size частей и выполняет их параллельно
    в пуле процессов. 
    """
    def __init__(self, n, a, b, chunk_size=250_000, num_workers=None):
        self.n = n
        self.a = a
        self.b = b
        self.chunk_size = chunk_size
        self.num_workers = num_workers or mp.cpu_count()
        
        # Буфер для хранения сгенерированных данных
        self._data = []
        self._index = 0
        self._generated = False
    
    def _generate_all(self, total_items):
        """Генерирует total_items кортежей параллельно."""
        # Разбиваем на чанки
        num_chunks = (total_items + self.chunk_size - 1) // self.chunk_size
        chunks = []
        
        for i in range(num_chunks):
            # Последний чанк может быть меньше
            size = min(self.chunk_size, total_items - i * self.chunk_size)
            chunks.append((self.n, self.a, self.b, size))
        
        # Выполняем параллельно
        with mp.Pool(processes=self.num_workers) as pool:
            results = pool.map(_generate_chunk, chunks)
        
        # Собираем все результаты в один список
        self._data = []
        for chunk in results:
            self._data.extend(chunk)
        
        self._generated = True
        self._index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if not self._generated:
            raise RuntimeError("Сначала вызовите generate(total_items)")
        
        if self._index >= len(self._data):
            raise StopIteration
        
        item = self._data[self._index]
        self._index += 1
        return item
    
    def generate(self, total_items):
        """Основной метод — генерирует total_items кортежей параллельно."""
        self._generate_all(total_items)
    
    def close(self):
        """Очищает данные."""
        self._data = []
        self._generated = False
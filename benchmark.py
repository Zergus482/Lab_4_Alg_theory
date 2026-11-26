import time
from tasks import task2_tuples_generator
from parallel_generator import ParallelTupleGenerator


def run_benchmark(total_items=1_000_000, n=10, a=-5, b=5):
    print(f"--- Бенчмарк генерации {total_items} кортежей (длина {n}) ---")
    
    # 1. Последовательный генератор
    start_seq = time.time()
    gen_seq = task2_tuples_generator(n, a, b)
    for _ in range(total_items):
        next(gen_seq)
    time_seq = time.time() - start_seq
    
    # 2. Параллельный генератор
    start_par = time.time()
    gen_par = ParallelTupleGenerator(n, a, b, chunk_size=250_000)
    gen_par.generate(total_items)  # Генерируем всё сразу
    for _ in range(total_items):
        next(gen_par)
    gen_par.close()
    time_par = time.time() - start_par
    
    print(f"Последовательный генератор: {time_seq:.4f} сек")
    print(f"Параллельный генератор:     {time_par:.4f} сек")
    
    speedup = time_seq / time_par
    print(f"Ускорение (Speedup):        {speedup:.2f}x")
    
    if speedup > 1.0:
        print(" Параллельная версия БЫСТРЕЕ")
    else:
        print("  Параллельная версия МЕДЛЕННЕЕ")


if __name__ == "__main__":
    run_benchmark()
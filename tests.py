import pytest
from tasks import task1_cities_generator, task2_generate_matrix, task3_format_table

def test_task1_cities():
    cities = ["A", "B", "C"]
    gen = task1_cities_generator(cities, count=7)
    result = list(gen)
    assert result == ["A", "B", "C", "A", "B", "C", "A"]

def test_task1_empty_list():
    with pytest.raises(ValueError):
        list(task1_cities_generator([], count=5))

def test_task2_matrix():
    matrix = task2_generate_matrix(n=3, a=0, b=1, rows=2)
    assert len(matrix) == 2
    assert len(matrix[0]) == 3
    for row in matrix:
        for val in row:
            assert 0 <= val <= 1

def test_task3_table():
    text = "w1 w2 w3 w4 w5 w6 w7"
    rows = task3_format_table(text, cols=3)
    # Должно отбросить w7, так как 7 // 3 = 2 строки (6 слов)
    assert len(rows) == 2
    assert rows[0] == ("w1", "w2", "w3")
    assert rows[1] == ("w4", "w5", "w6")

def test_task3_empty():
    assert task3_format_table("") == []
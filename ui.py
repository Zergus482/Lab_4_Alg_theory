import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QTabWidget, QWidget, 
                               QVBoxLayout, QHBoxLayout, QPushButton, QTextEdit, 
                               QLineEdit, QLabel, QMessageBox, QSpinBox)
from tasks import task1_cities_generator, task2_generate_matrix, task3_format_table
from benchmark import run_benchmark

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Лаб. работа №4: Генераторы (Вариант 15)")
        self.resize(600, 400)

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.tabs.addTab(self.create_tab1(), "Задание 1 (Города)")
        self.tabs.addTab(self.create_tab2(), "Задание 2 (Кортежи)")
        self.tabs.addTab(self.create_tab3(), "Задание 3 (Таблица)")
        self.tabs.addTab(self.create_tab_benchmark(), "Well-done (Бенчмарк)")

    def create_tab1(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        self.text_edit1 = QTextEdit()
        self.text_edit1.setReadOnly(True)
        btn = QPushButton("Сгенерировать первые 20 городов")
        btn.clicked.connect(self.run_task1)
        layout.addWidget(btn)
        layout.addWidget(self.text_edit1)
        return widget

    def run_task1(self):
        try:
            cities = ["Москва", "Ульяновск", "Самара", "Уфа", "Омск", "Тула"]
            gen = task1_cities_generator(cities)
            result = [next(gen) for _ in range(20)]
            self.text_edit1.setText(", ".join(result))
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))

    def create_tab2(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        self.text_edit2 = QTextEdit()
        self.text_edit2.setReadOnly(True)
        btn = QPushButton("Сгенерировать матрицу 20x20")
        btn.clicked.connect(self.run_task2)
        layout.addWidget(btn)
        layout.addWidget(self.text_edit2)
        return widget

    def run_task2(self):
        try:
            matrix = task2_generate_matrix(n=20, a=-5, b=5, rows=20)
            text = "\n".join([" ".join(map(str, row)) for row in matrix])
            self.text_edit2.setText(text)
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))

    def create_tab3(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        self.input3 = QLineEdit()
        self.input3.setPlaceholderText("Введите слова через пробел...")
        self.text_edit3 = QTextEdit()
        self.text_edit3.setReadOnly(True)
        btn = QPushButton("Сформировать таблицу (3 столбца)")
        btn.clicked.connect(self.run_task3)
        layout.addWidget(QLabel("Ввод:"))
        layout.addWidget(self.input3)
        layout.addWidget(btn)
        layout.addWidget(self.text_edit3)
        return widget

    def run_task3(self):
        try:
            text = self.input3.text()
            if not text.strip():
                raise ValueError("Введите хотя бы одно слово")
            rows = task3_format_table(text, cols=3)
            formatted = "\n".join([" ".join(row) for row in rows])
            self.text_edit3.setText(formatted if formatted else "Недостаточно слов для таблицы")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))

    def create_tab_benchmark(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        self.text_bench = QTextEdit()
        self.text_bench.setReadOnly(True)
        btn = QPushButton("Запустить бенчмарк (1 000 000 кортежей)")
        btn.clicked.connect(self.run_benchmark_ui)
        layout.addWidget(btn)
        layout.addWidget(self.text_bench)
        return widget

    def run_benchmark_ui(self):
        import io
        import contextlib
        
        self.text_bench.setText("Выполняется, пожалуйста подождите...")
        QApplication.processEvents()
        
        # Перехватываем вывод консоли в QTextEdit
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            run_benchmark()
        self.text_bench.setText(f.getvalue())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
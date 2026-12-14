import numpy as np


if __name__ == "__main__":
    # Задание 1. Создание векторов и матриц.
    hours = np.arange(0, 22, 3)
    line = np.linspace(0, 1, 5)
    zeros = np.zeros(6, dtype=int)
    unknown_table = np.full((2, 3), -1)
    identity = np.eye(3)

    print(hours)
    print("shape:", hours.shape, "ndim:", hours.ndim, "size:", hours.size, "dtype:", hours.dtype)
    print("line:", line)
    print("zeros:", zeros)
    print("unknown_table:", unknown_table, sep="\n")
    print("identity:", identity, sep="\n")

    # Задание 2. Индексы и срезы в векторе.
    print("Третий элемент:", hours[2])
    print("Последний элемент:", hours[-1])
    print("Индексы 2–5:", hours[2:6])
    print("Каждый второй элемент:", hours[::2])
    print("Обратный порядок:", hours[::-1])

    # Задание 3. Строки и столбцы таблицы температур.
    temperatures = np.array([
        [12, 14, 13, 15],
        [11, 13, 16, 17],
        [10, 12, 15, 18],
    ])
    print("temperatures:", temperatures.shape, temperatures.ndim, temperatures.size)
    print("Вторая строка, третий столбец:", temperatures[1, 2])
    print("Первая строка:", temperatures[0])
    print("Последний столбец:", temperatures[:, -1])
    print("Первые две строки без первого столбца:", temperatures[:2, 1:], sep="\n")
    center = temperatures[:2, 1:3]
    print("Центральный фрагмент:", center, center.shape, sep="\n")

    # Задание 4. Прямоугольные срезы.
    matrix = np.arange(1, 26).reshape(5, 5)
    first_rows = matrix[:3]
    last_rows = matrix[-2:]
    first_columns = matrix[:, :2]
    rectangle = matrix[1:4, 2:5]
    bottom_right = matrix[-2:, -2:]

    print("Первые три строки:", first_rows, first_rows.shape, sep="\n")
    print("Последние две строки:", last_rows, last_rows.shape, sep="\n")
    print("Первые два столбца:", first_columns, first_columns.shape, sep="\n")
    print("Строки 1–3, столбцы 2–4:", rectangle, rectangle.shape, sep="\n")
    print("Правый нижний угол:", bottom_right, bottom_right.shape, sep="\n")

    # Задание 5. Изменение элементов срезами.
    vector = np.array([10, 20, 30, 40, 50])
    vector[1:4] = 0
    small_matrix = np.arange(1, 10).reshape(3, 3)
    small_matrix[0, :] = -1
    small_matrix[1:, 1:] = 9
    print("Пример с вектором:", vector)
    print("Пример с матрицей:", small_matrix, sep="\n")

    # .copy() создаёт независимый массив. При присваивании changed_hours = hours
    # обе переменные ссылались бы на один массив, и замены изменили бы исходный hours.
    changed_hours = hours.copy()
    changed_hours[2:5] = 99
    changed_hours[::2] = -1
    print("Изменённый hours:", changed_hours)
    print("Исходный hours:", hours)

    changed_matrix = matrix.copy()
    changed_matrix[1, :] = 0
    changed_matrix[:, -1] = -1
    changed_matrix[1:4, 1:4] = 100
    print("Изменённая matrix:", changed_matrix, sep="\n")
    print("Исходная matrix:", matrix, sep="\n")

    # Задание 6. Изменение формы и транспонирование.
    numbers = np.arange(12)
    # В numbers 12 элементов, поэтому форма (3, 4) подходит.
    # Для формы (5, 3) нужно 15 элементов, и reshape вызовет ValueError.
    table = numbers.reshape(3, 4)
    transposed = table.T
    print("numbers.shape:", numbers.shape)
    print("table.shape:", table.shape)
    print("transposed.shape:", transposed.shape)

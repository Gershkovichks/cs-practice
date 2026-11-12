import numpy as np
#Задание 1
print("------ Задание 1 ------")

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

#Задание 2
print("\n------ Задание 2 ------")

print("Третий элемент", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Массив в обратном порядке:", hours[::-1])

#Задание 3
print("\n------ Задание 3 ------")

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])

mid_fragment = temperatures[0:2, 1:3]
print("Центральный фрагмент 2x2:\n", mid_fragment)

#Задание 4
print("\n------ Задание 4 ------")

matrix = np.arange(1, 26).reshape(5, 5)

first_three_rows = matrix[:3, :]
print("Первые три строки:\n", first_three_rows, "\nshape:", first_three_rows.shape)

last_two_rows = matrix[-2:, :]
print("Последние две строки:\n", last_two_rows, "\nshape:", last_two_rows.shape)

first_two_cols = matrix[:, :2]
print("Первые два столбца:\n", first_two_cols, "\nshape:", first_two_cols.shape)

mid_fragment = matrix[1:4, 2:5]
print("Строки 1–3 и столбцы 2–4:\n", mid_fragment, "\nshape:", mid_fragment.shape)

bottom_right = matrix[-2:, -2:]
print("Правый нижний блок 2x2:\n", bottom_right, "\nshape:", bottom_right.shape)

#Задание 5
print("\n------ Задание 5 ------")

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1

print("Исходный hours:", hours)
print("Изменённый hours:", changed_hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0         # вся вторая строка
changed_matrix[:, -1] = -1       # последний столбец
changed_matrix[1:4, 1:4] = 100   # центральный блок

print("Исходный matrix:\n", matrix)
print("Изменённый matrix:\n", changed_matrix)

#Задание 6
print("\n------ Задание 6 ------")

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("Shape numbers:", numbers.shape)
print("Shape table:", table.shape)
print("Shape transposed:", transposed.shape)

# reshape(3, 4) работает, так как произведение новых размеров (3 * 4 = 12) точно совпадаетс общим количеством элементов в исходном массиве numbers (12 элементов).
# reshape(5, 3) вызовет ошибку ValueError, потому что для такой матрицы требуется 5 * 3 = 15 элементов, а в массиве их всего 12.

from typing import List, Dict, Tuple, Union, Optional, Any
import numpy as np

def reshape_rows(values: list[float], width: int) -> list[list[float]]:
    if not values or len(values) % width != 0:
        return []

    arr = np.asarray(values, dtype=float)
    resh = arr.reshape(-1, width)

    return np.round(resh, 6).tolist()

def block(matrix: list[list[float]], rows: list[int], columns: list[int]) -> list[list[float]]:
    if not matrix or not matrix[0]:
        return []

    arr = np.asarray(matrix, dtype=float)
    sub_matrix = arr[np.ix_(rows, columns)]

    return np.round(sub_matrix, 6).tolist()

def column_means(matrix: list[list[float]]) -> list[float]:
    if not matrix or not matrix[0]:
        return []

    arr = np.asarray(matrix, dtype=float)
    means = np.mean(arr, axis=0)

    return np.round(means, 6).tolist()

def column_range(matrix: list[list[float]], column: int) -> float:
    if not matrix or not matrix[0]:
        return 0.0

    arr = np.asarray(matrix, dtype=float)
    col_data = arr[:, column]
    col_range = np.max(col_data) - np.min(col_data)

    return float(np.round(col_range, 6))

reshape_rows([12, 14.5, 11, 13, 15.5, 10.5], 3)
# [[12.0, 14.5, 11.0], [13.0, 15.5, 10.5]]

block([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [0, 2], [1, 2])
# [[2.0, 3.0], [8.0, 9.0]]

column_means([[1, 2], [3, 4], [5, 6]])    # [3.0, 4.0]
column_range([[1, 2], [5, 7]], 1)         # 5.0

from typing import List


def dot_product(vector1: List[float], vector2: List[float]) -> float:
    """
    Calculate the dot product of two vectors.

    Formula:
        A · B = Σ(Ai * Bi)
    """

    if len(vector1) != len(vector2):
        raise ValueError("Vectors must have the same dimensions.")

    result = 0.0

    for i in range(len(vector1)):
        result += vector1[i] * vector2[i]

    return result
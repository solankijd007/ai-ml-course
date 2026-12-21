"""Day 15 — NumPy Arrays & Vectorized Operations: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""
import numpy as np


# 1. Create 1D & 2D Arrays + Inspect .shape, .ndim, .dtype, .size
# TODO: Import numpy as np
# Create a 1D array of 5 numbers and a 2D array (2x3) and print their shape, ndim, dtype
arr_1d = np.array([1, 2, 3, 4, 5])
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print("1D Array Shape:", arr_1d.shape)
print("1D Array Dimensions:", arr_1d.ndim)
print("1D Array Data Type:", arr_1d.dtype)
print("1D Array Size:", arr_1d.size)
print("2D Array Shape:", arr_2d.shape)
print("2D Array Dimensions:", arr_2d.ndim)
print("2D Array Data Type:", arr_2d.dtype)
print("2D Array Size:", arr_2d.size)


# 2. Helper Functions (zeros, ones, arange, linspace, reshape)
# TODO: Create np.zeros((2, 3)), np.arange(1, 13).reshape(3, 4), and np.linspace(0, 1, 5)
zeros_arr = np.zeros((2, 3))
arange_arr = np.arange(1, 13).reshape(3, 4)
linspace_arr = np.linspace(0, 1, 5)


# 3. Vectorized Math & Boolean Filtering
# TODO: Given prices = np.array([100, 250, 80, 400]), apply 18% GST in 1 line,
# and filter prices > 150 using boolean indexing
prices = np.array([100, 250, 80, 400])
gst_prices = prices * 1.18
filtered_prices = gst_prices[gst_prices > 150]
print("Filtered Prices:", filtered_prices)
print("Filtered Prices Shape:", filtered_prices.shape)

# 4. 2D Slicing & axis=0 vs axis=1 Aggregations
# TODO: Create marks = np.array([[80, 90, 70], [60, 85, 95]])
# Print column means (axis=0) and row means (axis=1)
marks = np.array([[80, 90, 70], [60, 85, 95]])
print("Column Means (axis=0):", marks.mean(axis=0))
print("Row Means (axis=1):", marks.mean(axis=1))

# 5. Dot Product & Vector Norm (Embedding Math!)
# TODO: Compute np.dot(a, b) and np.linalg.norm(a) for a = np.array([3.0, 4.0]), b = np.array([1.0, 2.0])
a = np.array([3.0, 4.0])
b = np.array([1.0, 2.0])
dot_product = np.dot(a, b)
vector_norm = np.linalg.norm(a)
print("Dot Product:", dot_product)
print("Vector Norm:", vector_norm)

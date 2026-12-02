# Calculate various electric field from different shapes 
import numpy as np
import matplotlib.pyplot as plt


EPSILON_0 = 8.854_187_8128e-12  # F / m
K = 1 / (4 * np.pi * EPSILON_0)


def square_sheet(side_length, total_charge, n=41):
    """Uniformly charged square sheet in the x-y plane."""
    cell_width = side_length / n
    coordinates = np.linspace(
        -side_length / 2 + cell_width / 2,
        side_length / 2 - cell_width / 2,
        n,
    )
    x, y = np.meshgrid(coordinates, coordinates)
    positions = np.column_stack((x.ravel(), y.ravel(), np.zeros(n * n)))
    charges = np.full(n * n, total_charge / (n * n))
    return positions, charges

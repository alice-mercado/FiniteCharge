import matplotlib.pyplot as plt
import numpy as np

h = 10
w = 15
def f(x):
    return h/2*(1-np.cos(2*np.pi*x/w))
x = np.linspace(0, 10, 100)

plt.plot(x, f(x))
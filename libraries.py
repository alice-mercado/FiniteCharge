# import libraries first
import numpy as np # library for math in science/engineering 
import matplotlib.pyplot as plt #for plotting

#print(np.pi)
#help(np.linspace)

# this creates array the first is start, 2nd is end, 3rd is how many 
#linspace has 2 required inouts, start, stop 
#linspace also has other optional inputs that have default values
x = np.linspace(0, 10, 21)
y = x**2 #** raises to the power of the number after it

#this plots the actual data points and changes fontsize
plt.plot(x, y, "o-")

#this names the plot
plt.xlabel("The x axis, fontsize=20")
plt.ylabel("The y axis, fontsize=20")

#this saves the plot always us png
plt.savefig("myplot.png", dpi=300)
plt.show()
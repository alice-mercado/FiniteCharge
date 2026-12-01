# import libraries first
import numpy as np # library for math in science/engineering 
import matplotlib.pyplot as plt #for plotting

#print(np.pi)
#help(np.linspace)

# this creates array the first is start, 2nd is end, 3rd is how many 
#linspace has 2 required inouts, start, stop 
#linspace also has other optional inputs that have default values
x1 = np.linspace(0, 10, 11)
x2 = np.linspace(0, 10, 5)

# compute with arrays
y1 = 3* x1**2
y2 = 6 * x2**2

#this plots the actual data points and changes fontsize
#plt.plot(x, y, "o-")

#this creates an empty figure 
plt.figure(dpi=75)

#this cretes the plot
#the o creates dots on the plot & the - connect the dots, the rgb is for color using color=
#to continue the line of code to next line use \
rgb = [0.7,0.1,0.10]
plt.plot(x1, y1, "o-", color=rgb, \
        label = 'First')
plt.plot(x2, y2, "o--", color='blue', \
        label = 'Second')
        
#this tells how far the axis go
plt.xlim(0, 10)
plt.ylim(0,600)
plt.grid(True)

plt.xlabel('this', fontsize=20)
plt.xticks(fontsize=15)

plt.ylabel('that', fontsize=20)
plt.yticks(fontsize=15)

plt.legend(fontsize=20)
plt.tight_layout() #this forces graoh to fit 
plt.show()
plt.savefig('myplot.png', dpi=300)
#this saves the plot always us png
#plt.savefig("myplot.png", dpi=300)
#plt.show()
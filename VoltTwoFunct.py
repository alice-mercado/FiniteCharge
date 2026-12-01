import numpy as np
import matplotlib.pyplot as plt

#create the variables for the volt equations 
#to convert f to angular f multiply by 2 * pi * f 
A = 170
f = 60
omega = f * np.pi * 2

#create array
time1 = np.linspace(0, 0.1, 1001)
time2 = np.linspace(0, 0.1, 10)

#create the equation for voltages
volt1 = A * np.sin(omega * time1)
volt2 = A * np.sin(omega * time2)

#plot the functions 
plt.plot(time1, volt1, color = 'magenta', \
        label = 't = 1001')
plt.plot(time2, volt2, 'o-', color = 'cyan', \
        label = 't = 10',)
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)')

plt.grid(True, color = 'grey')

plt.legend(loc='upper left', fontsize=12)
plt.tight_layout()


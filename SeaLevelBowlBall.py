import numpy as np
import matplotlib.pyplot as plt
from atmosphere import air_properties


g = 9.8 # Force/mass from gravity

# Initial values
y = 50000 # meters
v = 0.0 # meters/second
t = 0.0 # seconds

#background properties
CD = .47
m = 5.89 #kg
r = .12
A = np.pi * (r**2)
#airDen = 1.25
dt = 0.01 # Time step in seconds
big_N = int(1e6) # A big integer, bigger than necessary

# Arrays to store values
t_array = np.zeros(big_N) # An array of a million zeros
y_array = np.zeros(big_N) # An array of a million zeros
v_array = np.zeros(big_N) # An array of a million zeros

index = 0 # For indexing (counting) within arrays
#for plotting arrays the first one used is the x axis, then y axis

while y > 0:
  t_array[index] = t
  y_array[index] = y
  v_array[index] = v
  
  airDen =  air_properties(y)[2]
  # For VARYING acceleration, compute F & a here.
  F_drag = -0.5 * CD * airDen * A * v * abs(v)
  F_grav = -m * g
  F_net = F_grav + F_drag
  #put the drag formula 
  #a = Fdrag/mass
  a = F_net/m #total F
  
  t = t + dt
  y = y + v*dt
  v = v + a*dt
  
  index = index + 1 # Go to next spot in array
  
# Array "SLICING" to keep only PART of an array
t_array = t_array[0:index]
y_array = y_array[0:index]
v_array = v_array[0:index]

import matplotlib.pyplot as plt
#plot height vs Time

fig, (ax1, ax2) = plt.subplots(2,1, sharex=True)

# Top plot
ax1.plot(t_array, y_array)
ax1.set_xlabel("Time (s)")
ax1.set_ylabel("Height (m)")
ax1.legend()
ax1.grid(True)

# Bottom plot
ax2.plot(t_array, v_array)
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Velocity (m/s)")
ax2.legend()
ax2.grid(True)

max_Speed = np.min(v_array)
print(np.abs(max_Speed), 'is the max speed')

index_MaxSpeed = np.argmin(v_array)
time_MaxSpeed = t_array[index_MaxSpeed]
print(np.abs(time_MaxSpeed), 'seconds, is when the ball reached max speed')

print(t_array[-1], "seconds") # LAST value
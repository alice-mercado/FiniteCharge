import numpy as np
from numpy.random import rand
import matplotlib.pyplot as plt

def nuclear_Decay(N_time, parent_nuclei, daughter_nuclei, lam_decay, delt_time):
  
  grand_daught_nuclei = 0
  
  time_array = np.zeros(N_time)
  parent_array = np.zeros(N_time)
  daughter_array = np.zeros(N_time)
  g_daught_array = np.zeros(N_time)
  
  for time_step in range(N_time):
    p = lam_decay * delt_time

    parent_counter = 0
    daught_counter = 0
    
    for time_index in range(parent_nuclei):
      r = rand()
      if r < p:
        parent_counter = parent_counter + 1
        
    for time_index in range(daughter_nuclei):
      r = rand()
      if r < p:
        daught_counter = daught_counter + 1
      # End of the current nuclei
    
    #here it removes the nuclei that decayed
    parent_nuclei = parent_nuclei - parent_counter
    
    #here it add the decayed nuclei to the daughter nuclei
    daughter_nuclei = daughter_nuclei + parent_counter - daught_counter
    
    # here it adds the decayed daughter nuclei to the granddaughter 
    grand_daught_nuclei = grand_daught_nuclei + daught_counter
    
    #prints those results out
    print('# of parent:', parent_nuclei,'# of daughter nuclei:', daughter_nuclei, '# of grand-daughters:', grand_daught_nuclei)
    
    time_array[time_step] = time_step * delt_time 
    parent_array[time_step] = parent_nuclei
    daughter_array[time_step] = daughter_nuclei
    g_daught_array[time_step] = grand_daught_nuclei


  return time_array, parent_array, daughter_array, g_daught_array
N_time = 1000
parent_nuclei = 1000
daughter_nuclei = 0
grand_daught_nuclei = 0
lam_decay = 1 #sec ^-1
delt_time = 0.01
time_array, parent_array, daughter_array, g_daught_array = nuclear_Decay(N_time, parent_nuclei, daughter_nuclei, lam_decay, delt_time)

#plots
plt.plot(time_array, parent_array)
plt.plot(time_array, daughter_array)
plt.plot(time_array, g_daught_array)
plt.show()
import numpy as np
import matplotlib.pyplot as plt 

#Parameters
'''
L is length rod (m), I is elec current (AMPS), d distance from rod (m) 
Mew0 is permeability of free space constant
'''
Mew0 = 1.257e-6 #PFS constant
I = 1.5 #AMPS
L = .1 #Meters 
d = .03 #Meters

#the number of rectangles & LOI
numRect = 100
LowerLimit = -L/2
UpperLimit = L/2

#find the total x width & the segments & midpoints of each reactangle 
totalWidth = UpperLimit - LowerLimit
deltaX = totalWidth / numRect
midPoint = LowerLimit + (deltaX / 2)
Sum = 0 

while midPoint < UpperLimit:

#each part of funct. & finds height
  numerator = Mew0 * I * d 
  denominator = 4*np.pi*(d**2 + (midPoint**2))**(3/2)
  height = numerator / denominator 
  
#adds rectangle area to prior area
  Sum = Sum + (height * deltaX)

#goes to next midpoint rect  
  midPoint = midPoint + deltaX
  microTesla = Sum * 1e6

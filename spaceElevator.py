import numpy as np
import matplotlib.pyplot as plt

#parameters 
#g = 9.8
G = 6.67e-11
massEarth = 5.97219e24
RadEarth = 6.371e6
density = 7900
#height of all blocks
totalHeight = 10000 #meters
area = 1 
numBlock = 1000

dx = totalHeight / numBlock 
halfofBlock = dx/2
volume = dx * area
blockMass = density * volume
weight = blockMass * G
omega = 7.292e-5

#this makes an empty array, the for height/forces it changes depending on which block
#this goes until until numBlock ends 
#emptyArray = np.zeros
yArray = np.zeros(numBlock)
forcesArray = np.zeros(numBlock)
centrigArray = np.zeros(numBlock)

topBlock = blockMass * G 

for blockIndex in range(numBlock):
  yArray[blockIndex] = blockIndex * dx + halfofBlock
  r = RadEarth + yArray[blockIndex]
  gEarth = (G*massEarth) / (r**2)
  centrig = (omega**2) * r
  totalAccel = gEarth - centrig
  blockWeight = totalAccel * blockMass
  forcesArray[blockIndex] = (blockIndex + 1) * blockWeight
  
#plotting forces and height 
plt.plot(yArray, forcesArray, 'o-')
plt.xlabel('height')
plt.ylabel('force')
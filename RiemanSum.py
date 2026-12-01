import numpy as np
import matplotlib.pyplot as plt 

#parameters
NumRect = 3
MinNum = 0 
MaxNum = 10 
totalWidth = MaxNum - MinNum 
DeltaX =  totalWidth / NumRect

#define function 
y = x
RiemannSum = 0
midPoint = MinNum + (DeltaX / 2)

while midPoint < MaxNum:
  

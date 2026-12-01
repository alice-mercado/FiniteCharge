import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import root_scalar

#parameters
h = 10 
w = 15
g = 9.81 #grav
ground_L = 40 #m

#ground curve
def ground_funct(x, h, w):
    return h/2*(1-np.cos(2*np.pi*x/w))

x = np.linspace(0, 10, 100)

#projectile funct
def project_funct(x, v_xInitial, v_yInitial):
    return (v_yInitial/v_xInitial)*(x) - (g/(2*(v_xInitial)**2))*(x)**2
v_xInitial = 15 #m/s
v_yInitial = 15 #m/s

#this is where the projectile and ground functions are equal meaning intersection
def ground_projectile(x, h, w, v_xInitial, v_yInitial):
    return project_funct(x, v_xInitial, v_yInitial) - ground_funct(x, h, w)

#where the high/lows of the hill are 
def find_landing(h, w, v_xInitial, v_yInitial):
    ground_interval = w/2
    x_max = w/2 #m
    x_min = 1e-6
    count = 0

    while True:
        #check if the project has touched the ground

        ground_min = ground_projectile(x_min, h, w, v_xInitial, v_yInitial)
        ground_max = ground_projectile(x_max, h, w, v_xInitial, v_yInitial)
        if ground_min * ground_max < 0:
            where_hit = root_scalar(ground_projectile, args=(h, w, v_xInitial, v_yInitial), bracket=[x_min, x_max])
            x_hit = where_hit.root
            y_hit = ground_funct(x_hit, h, w)

            print(f"landed here: ({x_hit}, {y_hit})")
            return x_hit, y_hit
        
        count = count + 1
        if count > 1000:
            return np.nan, np.nan
        #break
        else:
            x_min = x_max
            x_max = x_min + ground_interval

#angle of the projectile, speed
def speed_angle(v, angle):
    angle_radian = np.radians(angle)
    v_xInitial = v * np.cos(angle_radian)
    v_yInitial = v * np.sin(angle_radian)
    return v_xInitial, v_yInitial

v_xInitial, v_yInitial = speed_angle(15, 45)
find_landing(10, 15, v_xInitial, v_yInitial)

def loop_speed(h, w, angles, v_min, v_max, num_speeds = 100):
    speeds = np.linspace(v_min, v_max, num_speeds)
    x_cordinate = np.zeros(num_speeds)
    y_cordinate = np.zeros(num_speeds)

    for index in range (num_speeds):
        v = speeds[index]
        v_xInitial, v_yInitial = speed_angle(v, angles)

        x_cordinate[index], y_cordinate[index] = find_landing(h, w, v_xInitial, v_yInitial)

    return speeds, x_cordinate, y_cordinate

#run loop_speed function
speeds, x_speed, y_speed = loop_speed(2, 45, 20, 1, 25, 200)

#plot the x landing position vs speed
plt.figure()
plt.plot(speeds, x_speed)
plt.xlabel('initial speed (m/s)')
plt.ylabel('x landing position (m)')
plt.title('Projectile Landing Position vs Initial Speed')
plt.grid(True)

#plot the y landing position vs speed
plt.figure()
plt.plot(speeds, y_speed)
plt.xlabel('initial speed (m/s)')
plt.ylabel('y landing position (m)')
plt.title('Projectile Landing Position vs Initial Speed')
plt.grid(True)
#plt.show()

#this will loop through different angles and plot the landing position vs speed for each angle
def loop_angles(h, w, angle, v_min, v_max, num_angles, num_speeds = 100):
    speeds = np.linspace(v_min, v_max, num_speeds)

    x_cordinate = np.zeros(num_speeds)
    y_cordinate = np.zeros(num_speeds)

    for speedIndex in range(num_speeds):
        v = speeds[speedIndex]
        v_xInitial, v_yInitial = speed_angle(v, angle)

        x_cordinate[speedIndex], y_cordinate[speedIndex] = find_landing(h, w, v_xInitial, v_yInitial)

    return speeds, x_cordinate, y_cordinate

#plot the angles vs speed for x and y landing positions
#define the angles to loop through
speeds, x_30 , y_30 = loop_angles(2, 45, 30, 1, 25, 1, 200)
speeds, x_45 , y_45 = loop_angles(2, 45, 45, 1, 25, 1, 200)
speeds, x_60 , y_60 = loop_angles(2, 45, 60, 1, 25, 1, 200)

print("Speeds:", speeds)

#plot the x landing position vs speed for different angles
plt.figure()
plt.plot(speeds, x_30, label='30 degrees')
plt.plot(speeds, x_45, label='45 degrees')
plt.plot(speeds, x_60, label='60 degrees')
plt.xlabel('initial speed (m/s)')
plt.ylabel('x landing position (m)')
plt.title('Projectile Landing Position vs Initial Speed for Different Angles')
plt.legend()
plt.grid(True)
#plt.show()


#plot the y landing position vs speed for different angles
plt.figure()
plt.plot(speeds, y_30, label='30 degrees')
plt.plot(speeds, y_45, label='45 degrees')
plt.plot(speeds, y_60, label='60 degrees')
plt.xlabel('initial speed (m/s)')
plt.ylabel('y landing position (m)')
plt.title('Projectile Landing Position vs Initial Speed for Different Angles')
plt.legend()
plt.grid(True)
plt.show()
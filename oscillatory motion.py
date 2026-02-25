import numpy as np
import matplotlib.pyplot as plt

theta_0 = np.pi/6
omega_0 = 0
l, g = 1.0, 9.8
t0, tf = 0, 10
dt = 0.001
mass = 0.5

t=np.arange(t0,tf,dt)
theta = np.zeros(t.size)
omega = np.zeros(t.size)
energy=np.zeros(t.size)
theta[0]= theta_0;
omega[0]= omega_0;

def calc_r(r1,v1,dt):
    r2 = r1+ v1*dt
    return r2

def calc_v(v1,a1,dt):
    v2 = v1+ a1*dt
    return v2

def calc_e(w,angle):
    e = mass * (1/2*(l*l*w*w) + g*l*(1-np.cos(angle)))
    return e


energy[0]=calc_e(omega[0],theta[0])
for i in range(t.size-1):
    omega[i+1]=calc_v(omega[i],-1*g/l*(theta[i]),dt)
    theta[i+1]=calc_r(theta[i],omega[i],dt)
    energy[i+1] = calc_e(omega[i+1], theta[i+1])
    
plt.plot(t,theta)
plt.plot(t,energy)
plt.xlabel('t(s)')
plt.ylabel('theta (radians)')
plt.title('Non-linear Pendulum')
plt.show()
    
    

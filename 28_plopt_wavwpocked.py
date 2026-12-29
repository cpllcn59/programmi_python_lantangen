 
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.animation as anim




# Define shape of wavepacket



x = np.linspace(-np.pi, np.pi, 200)
f = lambda x: np.exp(- x**2 / 2) * np.cos(10*x)
y = f(x)

# Initialize plot
fig, ax = plt.subplots(figsize = (7, 5))
wavepacket, = ax.plot(x, y, "-", color = "C3", lw = 2)

ax.set_xticks([-np.pi, -np.pi/2, 0, np.pi/2, np.pi])
ax.set_xticklabels((r"-$\pi$", r"-$\pi/2$", "0", r"$\pi/2$", r"$\pi$"))
ax.set_yticks((-1, 0, 1))
ax.set_title(r"A wave packet")

# Transpose f(x) -> f(x - ct)
def shift(t, c = 1):
    # Transpose the wave
    new_y = f(x - c*t)
    wavepacket.set_ydata(new_y)
    return(wavepacket,)
# Animate
ani = anim.FuncAnimation(fig, shift, frames = 200, fargs = (-0.03,),
                         interval = 30, blit = True)

plt.show()


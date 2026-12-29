import numpy as np
from numpy import *
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.pyplot import *
from matplotlib.animation import FuncAnimation

x=arange(0,30,0.01)
y=sin(x)
plot(y)
fig=plt.figure()
ax=plt.subplot(1,1,1)
data_skip=50

def init_func():
    ax.clear()
    plt.xlabel('pi')
    plt.ylabel('sin(pi)')
def update_plot(i):
    ax.plot(x[i:i+10] ,y[i:i+10], color ='g')
                                
    ax.scatter(x[i],y[i],marker='o',color='r')

                           
plt.xlim(x[0],x[-1])
plt.ylim(-1,1)


anim=FuncAnimation(fig,update_plot,frames=np.arange(0,len(x),data_skip),init_func=init_func,interval=20)
anim.save('sine.mp4',dpi=30,fps=150,writer='ffmpeg')










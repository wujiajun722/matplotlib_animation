from matplotlib.tri import (Triangulation, UniformTriRefiner, CubicTriInterpolator)
import matplotlib.pyplot as plt
import numpy as np
from numpy import vectorize,pi
from scipy.integrate import quad

a=1. #圆环半径
q=1. #带电量
eps=1e-5 #防止奇点附近值过大
d_phi=lambda theta,x,y,z : q/np.sqrt((x-a*np.cos(theta))**2+(y-a*np.sin(theta))**2+z**2+eps)

#利用vectorize装饰器一次传入一组x,y,z值作为参数进行积分
@vectorize
def Quad(f_handle,x,y,z):
    return quad(f_handle,0,2*pi,args=(x,y,z))[0]



n_angles = 30
n_radii = 15
min_radius = 0.2*a
radii = np.concatenate((np.linspace(min_radius, 0.95*a, n_radii),np.linspace(1.05*a, 2*a, n_radii)),axis=0)
angles = np.linspace(0, 2 * np.pi, n_angles, endpoint=False)
angles = np.repeat(angles[..., np.newaxis], 2*n_radii, axis=1)
angles[:, 1::2] += np.pi / n_angles

x = (radii*np.cos(angles)).flatten()
y = (radii*np.sin(angles)).flatten()
V = Quad(d_phi,x,y,0)

triang = Triangulation(x, y)
triang.set_mask(
    np.logical_or(
        np.logical_and(
            np.hypot(x[triang.triangles].mean(axis=1),y[triang.triangles].mean(axis=1))< 1.05*a,
            np.hypot(x[triang.triangles].mean(axis=1),y[triang.triangles].mean(axis=1))> 0.95*a,
        ),
        np.hypot(x[triang.triangles].mean(axis=1),y[triang.triangles].mean(axis=1))< min_radius
    )
)

refiner = UniformTriRefiner(triang)
tri_refi, z_test_refi = refiner.refine_field(V, subdiv=3)
tci = CubicTriInterpolator(triang, -V)
(Ex, Ey) = tci.gradient(triang.x, triang.y)
E_norm = np.sqrt(Ex**2 + Ey**2)

fig, ax = plt.subplots(figsize=(10,10),facecolor='w')
ax.set_aspect('equal')
ax.use_sticky_edges = False
ax.margins(0.07)
ax.triplot(triang, color='0.8')
levels = np.arange(0., 20., 1)
ax.tricontour(tri_refi, z_test_refi, levels=levels, cmap='hot',
              linewidths=[2.0, 1.0, 1.0, 1.0])
ax.quiver(triang.x, triang.y, Ex/E_norm, Ey/E_norm,
          units='xy', scale=10., zorder=3, color='blue',
          width=0.007, headwidth=3., headlength=4.)
coil=ax.plot(a*np.cos(np.linspace(0,2*pi,50)),a*np.sin(np.linspace(0,2*pi,50)),'k',linewidth=2)
ax.legend(coil,['coil'],loc=2)
ax.set_title('Gradient plot in the xoy plane of a wire coil')
fig.savefig('xoy.png',dpi=120)
plt.show()
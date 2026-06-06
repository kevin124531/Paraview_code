import math
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# High-res sphere for smooth renders
Nu, Nv = 200, 100
u = np.linspace(0, 2 * math.pi, Nu)
v = np.linspace(-math.pi / 2, math.pi / 2, Nv)
U, V = np.meshgrid(u, v)

X = np.cos(V) * np.cos(U)
Y = np.cos(V) * np.sin(U)
Z = np.sin(V)

# Temperature field
TEMP = 300 + 50 * np.cos(V) - 20 * np.cos(2 * V)

# Pressure field (spherical harmonic Y_3^2)
PRES = (15 / (4 * math.pi)) * np.cos(V)**2 * np.cos(2 * U)

fig = plt.figure(figsize=(14, 6))

# --- Temperature ---
ax1 = fig.add_subplot(121, projection='3d')
norm_t = (TEMP - TEMP.min()) / (TEMP.max() - TEMP.min())
colors_t = plt.cm.coolwarm(norm_t)
ax1.plot_surface(X, Y, Z, facecolors=colors_t, linewidth=0, antialiased=True, shade=True)
m1 = plt.cm.ScalarMappable(cmap='coolwarm')
m1.set_array(TEMP)
fig.colorbar(m1, ax=ax1, shrink=0.5, aspect=10, label='Temperature (K)')
ax1.set_title('Surface Temperature', fontsize=13, fontweight='bold')
ax1.set_xlabel('X'); ax1.set_ylabel('Y'); ax1.set_zlabel('Z')
ax1.view_init(elev=20, azim=45)
ax1.set_box_aspect([1, 1, 1])
ax1.axis('off')

# --- Pressure ---
ax2 = fig.add_subplot(122, projection='3d')
norm_p = (PRES - PRES.min()) / (PRES.max() - PRES.min())
colors_p = plt.cm.RdBu_r(norm_p)
ax2.plot_surface(X, Y, Z, facecolors=colors_p, linewidth=0, antialiased=True, shade=True)
m2 = plt.cm.ScalarMappable(cmap='RdBu_r')
m2.set_array(PRES)
fig.colorbar(m2, ax=ax2, shrink=0.5, aspect=10, label='Pressure (Y₃² harmonic)')
ax2.set_title('Surface Pressure (Spherical Harmonic Y₃²)', fontsize=13, fontweight='bold')
ax2.set_xlabel('X'); ax2.set_ylabel('Y'); ax2.set_zlabel('Z')
ax2.view_init(elev=20, azim=45)
ax2.set_box_aspect([1, 1, 1])
ax2.axis('off')

plt.suptitle('Sphere Temperature & Pressure Fields', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig('preview.png', dpi=150, bbox_inches='tight')
print("Saved preview.png")

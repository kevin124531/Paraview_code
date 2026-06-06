import math
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

A = 1.0
B = math.sqrt(2.0 / 3.0)
C = math.sqrt(1.0 / 3.0)

N = 10
coords = np.linspace(0, 2 * math.pi, N)
X, Y, Z = np.meshgrid(coords, coords, coords)

U = A * np.sin(Z) + C * np.cos(Y)
V = B * np.sin(X) + A * np.cos(Z)
W = C * np.sin(Y) + B * np.cos(X)
MAG = np.sqrt(U**2 + V**2 + W**2)

# --- Plot 1: 3D quiver (slice through middle) ---
fig = plt.figure(figsize=(14, 6))

ax1 = fig.add_subplot(121, projection='3d')
k_mid = N // 2
Xs, Ys, Zs = X[:,:,k_mid], Y[:,:,k_mid], Z[:,:,k_mid]
Us, Vs, Ws = U[:,:,k_mid], V[:,:,k_mid], W[:,:,k_mid]
Ms = MAG[:,:,k_mid].ravel()
colors = plt.cm.plasma((Ms - Ms.min()) / (Ms.max() - Ms.min()))
q = ax1.quiver(Xs, Ys, Zs, Us, Vs, Ws, length=0.5, normalize=True, linewidth=0.8, alpha=0.8)
ax1.set_title('Velocity Vectors (Z-slice)', fontsize=13, fontweight='bold')
ax1.set_xlabel('X'); ax1.set_ylabel('Y'); ax1.set_zlabel('Z')
ax1.view_init(elev=25, azim=-50)

# --- Plot 2: magnitude heat slice ---
ax2 = fig.add_subplot(122)
im = ax2.contourf(coords, coords, MAG[:,:,k_mid], levels=30, cmap='plasma')
fig.colorbar(im, ax=ax2, label='Velocity Magnitude')
ax2.set_title('Velocity Magnitude (Z mid-plane)', fontsize=13, fontweight='bold')
ax2.set_xlabel('X'); ax2.set_ylabel('Y')
ax2.set_aspect('equal')

plt.suptitle('3D ABC Vector Flow Field', fontsize=15, fontweight='bold', y=1.01)
plt.tight_layout()
plt.savefig('preview.png', dpi=150, bbox_inches='tight')
print("Saved preview.png")

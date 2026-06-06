import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

NX, NY = 60, 60
x = np.linspace(0, 6 * math.pi, NX)
y = np.linspace(0, 6 * math.pi, NY)
X, Y = np.meshgrid(x, y)
Z = np.sin(X) * np.cos(Y) + 0.5 * np.sin(2 * X + Y)

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_surface(X, Y, Z, cmap='coolwarm', linewidth=0, antialiased=True, alpha=0.95)
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10, label='Height')
ax.set_title('Wave Surface', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
ax.view_init(elev=30, azim=-60)
ax.set_box_aspect([1, 1, 0.4])
plt.tight_layout()
plt.savefig('preview.png', dpi=150, bbox_inches='tight')
print("Saved preview.png")

"""
Project 1: Wave Surface
Generates a structured 2D grid with a sinusoidal height field.
Output: wave_surface.vtk  (open in ParaView -> Color by 'height')
"""

import math

NX, NY = 60, 60
X_RANGE = (0.0, 6.0 * math.pi)
Y_RANGE = (0.0, 6.0 * math.pi)

dx = (X_RANGE[1] - X_RANGE[0]) / (NX - 1)
dy = (Y_RANGE[1] - Y_RANGE[0]) / (NY - 1)

points = []
heights = []

for j in range(NY):
    for i in range(NX):
        x = X_RANGE[0] + i * dx
        y = Y_RANGE[0] + j * dy
        z = math.sin(x) * math.cos(y) + 0.5 * math.sin(2 * x + y)
        points.append((x, y, z))
        heights.append(z)

n_points = NX * NY

# Build quad cells
cells = []
for j in range(NY - 1):
    for i in range(NX - 1):
        p0 = j * NX + i
        p1 = p0 + 1
        p2 = p0 + NX + 1
        p3 = p0 + NX
        cells.append((p0, p1, p2, p3))

n_cells = len(cells)

with open("wave_surface.vtk", "w") as f:
    f.write("# vtk DataFile Version 3.0\n")
    f.write("Wave Surface\n")
    f.write("ASCII\n")
    f.write("DATASET POLYDATA\n")
    f.write(f"POINTS {n_points} float\n")
    for x, y, z in points:
        f.write(f"{x:.6f} {y:.6f} {z:.6f}\n")

    f.write(f"\nPOLYGONS {n_cells} {n_cells * 5}\n")
    for c in cells:
        f.write(f"4 {c[0]} {c[1]} {c[2]} {c[3]}\n")

    f.write(f"\nPOINT_DATA {n_points}\n")
    f.write("SCALARS height float 1\n")
    f.write("LOOKUP_TABLE default\n")
    for h in heights:
        f.write(f"{h:.6f}\n")

print("Written: wave_surface.vtk")
print("ParaView tip: Color by 'height', apply a colormap like 'Cool to Warm'.")

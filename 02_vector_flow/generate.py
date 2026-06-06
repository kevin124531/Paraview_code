"""
Project 2: 3D Vector Flow Field (Beltrami/ABC flow)
Generates a 3D structured grid with velocity vectors.
Output: vector_flow.vtk  (open in ParaView -> Glyph or Stream Tracer filter)

ABC flow:  u = A*sin(z) + C*cos(y)
           v = B*sin(x) + A*cos(z)
           w = C*sin(y) + B*cos(x)
"""

import math

A, B, C = 1.0, math.sqrt(2.0 / 3.0), math.sqrt(1.0 / 3.0)

N = 20  # grid resolution per axis (20^3 = 8000 points)
L = 2.0 * math.pi

points = []
velocity = []
magnitude = []

for k in range(N):
    for j in range(N):
        for i in range(N):
            x = i / (N - 1) * L
            y = j / (N - 1) * L
            z = k / (N - 1) * L
            u = A * math.sin(z) + C * math.cos(y)
            v = B * math.sin(x) + A * math.cos(z)
            w = C * math.sin(y) + B * math.cos(x)
            mag = math.sqrt(u*u + v*v + w*w)
            points.append((x, y, z))
            velocity.append((u, v, w))
            magnitude.append(mag)

n_points = len(points)

with open("vector_flow.vtk", "w") as f:
    f.write("# vtk DataFile Version 3.0\n")
    f.write("ABC Vector Flow Field\n")
    f.write("ASCII\n")
    f.write("DATASET STRUCTURED_GRID\n")
    f.write(f"DIMENSIONS {N} {N} {N}\n")
    f.write(f"POINTS {n_points} float\n")
    for x, y, z in points:
        f.write(f"{x:.6f} {y:.6f} {z:.6f}\n")

    f.write(f"\nPOINT_DATA {n_points}\n")

    f.write("VECTORS velocity float\n")
    for u, v, w in velocity:
        f.write(f"{u:.6f} {v:.6f} {w:.6f}\n")

    f.write("\nSCALARS magnitude float 1\n")
    f.write("LOOKUP_TABLE default\n")
    for m in magnitude:
        f.write(f"{m:.6f}\n")

print("Written: vector_flow.vtk")
print("ParaView tips:")
print("  - Apply 'Stream Tracer' filter to visualize flow paths")
print("  - Apply 'Glyph' filter (Arrow) to show velocity vectors")
print("  - Color by 'magnitude'")

"""
Project 3: Sphere with Temperature and Pressure Fields
Generates an icosphere-based point cloud with two scalar fields:
  - temperature: hot at equator, cold at poles
  - pressure:    spherical harmonic Y(3,2) pattern

Output: sphere_temperature.vtk
ParaView tip: Color by 'temperature' or 'pressure', use 'Point Gaussian' or
              'Delaunay 2D' (after Extract Surface) for solid rendering.
"""

import math


def icosphere(subdivisions=4):
    """Build an icosphere by recursive subdivision."""
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    raw = [
        (-1,  phi, 0), ( 1,  phi, 0), (-1, -phi, 0), ( 1, -phi, 0),
        ( 0, -1,  phi), ( 0,  1,  phi), ( 0, -1, -phi), ( 0,  1, -phi),
        ( phi, 0, -1), ( phi, 0,  1), (-phi, 0, -1), (-phi, 0,  1),
    ]
    verts = []
    for v in raw:
        n = math.sqrt(sum(c*c for c in v))
        verts.append(tuple(c/n for c in v))

    faces = [
        (0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),
        (1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),
        (3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),
        (4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1),
    ]

    midpoint_cache = {}

    def midpoint(i, j):
        key = (min(i,j), max(i,j))
        if key in midpoint_cache:
            return midpoint_cache[key]
        v = tuple((a+b)/2 for a, b in zip(verts[i], verts[j]))
        n = math.sqrt(sum(c*c for c in v))
        verts.append(tuple(c/n for c in v))
        idx = len(verts) - 1
        midpoint_cache[key] = idx
        return idx

    for _ in range(subdivisions):
        new_faces = []
        for a, b, c in faces:
            ab = midpoint(a, b)
            bc = midpoint(b, c)
            ca = midpoint(c, a)
            new_faces += [(a,ab,ca),(b,bc,ab),(c,ca,bc),(ab,bc,ca)]
        faces = new_faces

    return verts, faces


verts, faces = icosphere(subdivisions=4)
n_points = len(verts)
n_faces = len(faces)

temperature = []
pressure = []

for x, y, z in verts:
    lat = math.asin(max(-1.0, min(1.0, z)))   # -pi/2 .. pi/2
    lon = math.atan2(y, x)                     # -pi .. pi

    # Temperature: hottest at equator (lat=0), coldest at poles
    temp = 300.0 + 50.0 * math.cos(lat) - 20.0 * math.cos(2 * lat)
    temperature.append(temp)

    # Pressure: real spherical harmonic Y_3^2 pattern
    pres = (15.0 / (4.0 * math.pi)) * math.cos(lat)**2 * math.cos(2 * lon)
    pressure.append(pres)

with open("sphere_temperature.vtk", "w") as f:
    f.write("# vtk DataFile Version 3.0\n")
    f.write("Sphere Temperature and Pressure Fields\n")
    f.write("ASCII\n")
    f.write("DATASET POLYDATA\n")
    f.write(f"POINTS {n_points} float\n")
    for x, y, z in verts:
        f.write(f"{x:.6f} {y:.6f} {z:.6f}\n")

    f.write(f"\nPOLYGONS {n_faces} {n_faces * 4}\n")
    for a, b, c in faces:
        f.write(f"3 {a} {b} {c}\n")

    f.write(f"\nPOINT_DATA {n_points}\n")

    f.write("SCALARS temperature float 1\n")
    f.write("LOOKUP_TABLE default\n")
    for t in temperature:
        f.write(f"{t:.4f}\n")

    f.write("\nSCALARS pressure float 1\n")
    f.write("LOOKUP_TABLE default\n")
    for p in pressure:
        f.write(f"{p:.6f}\n")

print(f"Written: sphere_temperature.vtk  ({n_points} points, {n_faces} triangles)")
print("ParaView tips:")
print("  - Color by 'temperature' (Cool to Warm colormap)")
print("  - Color by 'pressure' (Rainbow / Diverging colormap)")
print("  - Enable 'Surface With Edges' for the mesh")

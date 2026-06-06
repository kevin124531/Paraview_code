# Project 3 — Sphere with Temperature & Pressure Fields

An icosphere (2562 vertices, 5120 triangles) with two physically-motivated scalar fields
mapped onto its surface — inspired by planetary atmosphere modeling.

![Sphere Preview](preview.png)

## Fields

**Temperature** — hot at equator, cold at poles:
```
T(lat) = 300 + 50·cos(lat) − 20·cos(2·lat)    [Kelvin]
```

**Pressure** — spherical harmonic Y₃²(lat, lon):
```
P(lat, lon) = (15/4π)·cos²(lat)·cos(2·lon)
```

## Files
| File | Description |
|------|-------------|
| `generate.py` | Generates `sphere_temperature.vtk` (pure Python, no dependencies) |
| `sphere_temperature.vtk` | VTK PolyData icosphere with `temperature` and `pressure` scalars |
| `render_preview.py` | Matplotlib preview renderer |

## How to open in ParaView
1. **File → Open** → select `sphere_temperature.vtk` → **Apply**
2. Set representation to **Surface With Edges** to see the mesh
3. Color by **temperature** → colormap: **Cool to Warm**
4. Switch to **pressure** → colormap: **Blue to Red Diverging**

## Data details
- Mesh: icosphere subdivided 4× → 2562 points, 5120 triangles
- Scalar `temperature`: range ≈ 318–350 K
- Scalar `pressure`: range ≈ −1.19 to 1.19 (normalized harmonic)

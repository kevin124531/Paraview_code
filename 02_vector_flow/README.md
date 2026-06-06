# Project 2 — 3D ABC Vector Flow Field

An Arnold–Beltrami–Childress (ABC) flow field on a 20³ structured grid.
ABC flow is a classic model of chaotic 3D fluid motion used in turbulence research.

```
u = A·sin(z) + C·cos(y)
v = B·sin(x) + A·cos(z)      A=1, B=√(2/3), C=√(1/3)
w = C·sin(y) + B·cos(x)
```

![Vector Flow Preview](preview.png)

## Files
| File | Description |
|------|-------------|
| `generate.py` | Generates `vector_flow.vtk` |
| `vector_flow.vtk` | VTK StructuredGrid with `velocity` vector field and `magnitude` scalar |
| `render_preview.py` | Matplotlib preview renderer |

## How to open in ParaView
1. **File → Open** → select `vector_flow.vtk` → **Apply**
2. Color by **magnitude** (Plasma colormap)
3. Apply **Glyph** filter (type: Arrow) to visualize velocity directions
4. Apply **Stream Tracer** filter to trace flow paths through the volume

## Data details
- Grid: 20 × 20 × 20 points over [0, 2π]³
- Vector: `velocity` (u, v, w)
- Scalar: `magnitude` = |velocity|

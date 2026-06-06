# Project 1 — Wave Surface

A 60×60 structured quad mesh representing a sinusoidal surface:

```
z = sin(x)·cos(y) + 0.5·sin(2x + y)
```

![Wave Surface Preview](preview.png)

## Files
| File | Description |
|------|-------------|
| `generate.py` | Generates `wave_surface.vtk` (no dependencies beyond Python stdlib) |
| `wave_surface.vtk` | VTK PolyData mesh with `height` scalar field |
| `render_preview.py` | Matplotlib preview renderer |

## How to open in ParaView
1. **File → Open** → select `wave_surface.vtk` → **Apply**
2. Set colormap to **Cool to Warm**
3. Color by **height**
4. Set representation to **Surface**

## Data details
- Grid: 60 × 60 points, 59 × 59 quad cells
- Scalar: `height` — surface elevation (range ≈ −1.5 to 1.5)

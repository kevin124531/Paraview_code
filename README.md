# ParaView Sample Projects

Three scientific visualization datasets generated with Python and visualized in ParaView.
Each project includes a `.vtk` file (open directly in ParaView), a generator script, and a preview render.

---

## Project 1 — Wave Surface
A structured sinusoidal surface mesh colored by elevation.

![Wave Surface](01_wave_surface/preview.png)

→ [View project](01_wave_surface/README.md)

---

## Project 2 — 3D ABC Vector Flow Field
A chaotic 3D flow field (Arnold–Beltrami–Childress) with velocity vectors and magnitude.
Best explored with ParaView's **Stream Tracer** and **Glyph** filters.

![Vector Flow](02_vector_flow/preview.png)

→ [View project](02_vector_flow/README.md)

---

## Project 3 — Sphere Temperature & Pressure
An icosphere with temperature (equator-to-pole gradient) and pressure
(spherical harmonic Y₃²) scalar fields — inspired by planetary atmosphere models.

![Sphere](03_sphere_temperature/preview.png)

→ [View project](03_sphere_temperature/README.md)

---

## Quick Start

Each project folder contains `generate.py`. Run it to (re)generate the `.vtk` file:

```bash
cd 01_wave_surface && python generate.py
cd 02_vector_flow  && python generate.py
cd 03_sphere_temperature && python generate.py
```

Then open the `.vtk` file in ParaView: **File → Open → Apply**.

# ViSAGE

**Interactive 3D visualization for SAGE semi-analytic galaxy formation outputs.**

ViSAGE renders dark matter haloes and SAGE galaxies together in a browser-based interactive viewer, powered by [PyVista](https://pyvista.org) and [Trame](https://kitware.github.io/trame/). It is designed to work directly with the output of [SAGE26](https://github.com/MBradley1985/SAGE26), and includes guided setup flows for its companion tools: [SAGEswarm](https://github.com/MBradley1985/SAGEswarm) (PSO calibration), [LightSAGE](https://github.com/MBradley1985/LightSAGE) (lightcones; ViSAGE's fork of [`sage-home/sage-lightcone`](https://github.com/sage-home/sage-lightcone)), the Tree converter, MIMIC, DarkSAGE and DustySAGE.

![Mini-Millennium at z = 0 in ViSAGE.](images/hero.jpg)
*Mini-Millennium at z = 0 in ViSAGE.*


---

## Key features

| Feature | Description |
|---|---|
| Dual layers | Haloes and galaxies rendered simultaneously as world-space gaussian splats |
| Timeline | Scrub, play, pause, and step through every snapshot at 0.1×–5× speeds |
| Layer controls | Toggle visibility, adjust opacity, choose colour-by mode, pick from 27 colormaps |
| Structure mode | Layered galaxies: cold-gas envelope + outer CGM/Hot envelope, sized by SAGE fields |
| Navigation | Fly to a galaxy by its ID or a Find preset, or to a sphere, box or slice region — Focus hides everything outside |
| Regions | Spheres, boxes and slices with drag handles, live counts and saved regions; the active region feeds plots and exports |
| Tab-aware Focus | One button that does the right thing on whatever tab you're in |
| Selection | Double-click a galaxy: ringed with its group, a card with its properties and group, browsing by member / central / nearest / history, and a Find list of presets |
| Tracking | Follow a galaxy or its halo through the snapshots, and save it as a movie |
| HD mode | A detailed 3D model of the selected galaxy and its whole group from its SAGE properties — arms, bars, bulges, dust, tidal features, halo gas — ray-marched on the GPU |
| Multi-model | Switch between SAGE flavours of the same sim; overlay two compatible models simultaneously |
| Lightcone Mode | Open a LightSAGE lightcone output in the same Explore UI; the snapshot slider becomes a redshift/time cut over the cone, plus an optional false-colour synthetic-photometry (SED) imaging layer |
| Plotting | SAGE26's diagnostic plots with observations, for the whole catalogue or any selection, with the Filters and Environments applied; PNG, PDF, JPEG, SVG |
| Launch Mode | Install, set up and run SAGE26, LightSAGE, SAGEswarm, the Tree converter, MIMIC, DarkSAGE or DustySAGE with big buttons (every setting under All settings), watch each run's progress beside its terminal, and open the result straight in ViSAGE; SAGE26 can run under MPI |
| Story Mode | Author JSON "stories" and play them back as full presentations over the live 3D view — text/media/equation overlays, camera motions, time sweeps; render a story to an MP4 (`--render`) |
| Embedded console | A real shell terminal and natural-language SAGE commands in one tab, with several sessions and a pop-out window |
| Output | Screenshots (PNG/PDF/JPEG/SVG), movies (GIF/MOV/PNG-sequence) at 1–60 fps, 1×/2×/4× supersampling |
| Catalogue export | The whole box, a region or a group, one snapshot or a range, as CSV, HDF5, FITS or TXT |
| AI assistants | `visage --mcp` lets an AI assistant drive ViSAGE |
| HPC | `visage-hpc.sh` writes and submits the Slurm jobs; `--prepare` does a big run's heavy work once |
| Multi-CPU loading | Snapshot prefetch pool keeps playback smooth |
| Remote use | Trame web server — run on a cluster, view in any browser |
| Enter to run | Every input submits on Enter, equivalent to clicking its action button |

---

## Quick example

```bash
pip install sage-viewer
visage --par input/millennium.par
# → Open http://localhost:8080
```

---

## Supported simulations

- **miniMillennium** — 62.5 h⁻¹ Mpc box, 64 snapshots, lhalo_binary trees
- **microUchuu** — 100 h⁻¹ Mpc box, 50 snapshots, consistent_trees_ascii trees

---

## Documentation sections

- **[Getting Started](getting_started/installation.md)** — install and launch
- **[User Guide](user_guide/interface.md)** — UI reference and navigation controls
- **[Plotting](user_guide/plotting.md)** — diagnostic plots with observations
- **[Launch Mode](user_guide/launch_mode.md)** — guided SAGE26 / SAGEswarm / LightSAGE / Tree converter / MIMIC / DarkSAGE / DustySAGE setup flows
- **[Lightcone Mode](user_guide/lightcone.md)** — visualize a LightSAGE lightcone output
- **[Story Mode](user_guide/story_mode.md)** — author and present data-driven talks in the viewer
- **[Physics Reference](physics/haloes.md)** — field definitions and units
- **[API Reference](api/index.md)** — Python API for scripting and integration

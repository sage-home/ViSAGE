# Quickstart

## Three ways to launch

**Explore Mode** — view existing SAGE26 results using a full path to your `.par` file:

```bash
visage --par /path/to/SAGE26/input/millennium.par
```

**Launch Mode** — install, set up and run SAGE26, build a lightcone with LightSAGE, calibrate with SAGEswarm, convert merger trees with the Tree converter, or run MIMIC, DarkSAGE or DustySAGE. Run from your SAGE26 root (or the folder you want SAGE26 in) so ViSAGE finds your `.par` files and the tools automatically:

```bash
cd /path/to/SAGE26
visage
```

![The Launch Mode home page.](../images/launch.jpg)
*The Launch Mode home page.*

**Lightcone Mode** — view a LightSAGE `cli_lightcone` HDF5 output (built in Launch Mode's LightSAGE, or from a manual run):

```bash
visage --lightcone /path/to/lightcone.h5
```

See the [Launch Mode](../user_guide/launch_mode.md) and [Lightcone Mode](../user_guide/lightcone.md) guides for details.

## Explore Mode examples

### miniMillennium

```bash
visage --par input/millennium.par
```

Open the printed URL (default `http://localhost:8080`) in any browser.

### microUchuu

```bash
visage --par input/microuchuu.par --snap 49
```

## Common options

```bash
# Start at a specific snapshot
visage --par input/millennium.par --snap 32

# Use a specific port
visage --par input/millennium.par --port 8888

# Limit haloes per snapshot (faster on slower machines)
visage --par input/millennium.par --max-halos 20000

# Use all CPUs for loading
visage --par input/millennium.par --n-jobs -1
```

## First steps in the viewer

![The viewer on mini-Millennium at z = 0, with the Structure panel open.](../images/hero.jpg)
*The viewer on mini-Millennium at z = 0, with the Structure panel open.*

1. The scene loads at the requested snapshot (default: the last snapshot, z=0; snap 63 on miniMillennium).
2. Use the **timeline slider** in the toolbar to jump to any snapshot.
3. Press **▶ Play** to animate through cosmic time.
4. Open the **Structure** tab on the icon rail (right edge) and untick **Visible** under **Dark matter haloes** or **Galaxies**.
5. Set the galaxies' **Colour by** to **sSFR** to highlight star-forming galaxies.
6. **Double-click** a galaxy to select it, then press **Info** on the icon rail for its card, and **Go** to fly there.
7. Press **HD** (in the top bar) for a detailed model of the galaxy and its group. **Esc** returns to the normal view.

# Launch Mode

Launch Mode sets up and runs SAGE26, its two companion tools,
[LightSAGE](https://github.com/MBradley1985/LightSAGE) (lightcones; ViSAGE's
fork of [sage-lightcone](https://github.com/sage-home/sage-lightcone)) and
[SAGEswarm](https://github.com/MBradley1985/SAGEswarm) (calibration), and two
more of the SAGE family,
[DarkSAGE](https://github.com/arhstevens/DarkSAGE) and
[DustySAGE](https://github.com/dptriani/dusty-sage), and
[MIMIC](mimic.md), a framework for building SAMs from modules, and the
[tree converter](tree_converter.md), which turns other merger trees into ones
SAGE26 reads, without
leaving the viewer: big buttons for each choice, a progress page for each run,
and the model opening straight in ViSAGE when it's done.

## Opening Launch Mode

```bash
cd /path/to/SAGE26      # or the folder you want SAGE26 to live in
visage
```

Open the printed URL. From inside a model, the **Launch Mode** menu (the
SAGE-logo button, top-left of the toolbar) lists **SAGE26**, **LightSAGE** and
**SAGEswarm** (each opens that tool's page) and **Setup Wizard** (the home
page), then the models opened this session. MIMIC, the tree converter,
DarkSAGE and DustySAGE are on the home page.

## Home

Picture cards, one per tool, each saying whether it's installed: SAGE26,
LightSAGE, SAGEswarm, the [tree converter](tree_converter.md) and
[MIMIC](mimic.md), then DarkSAGE and DustySAGE sharing one card, split corner
to corner. Below them, **Load a previous model** lists every model and
lightcone ViSAGE can find (size, date, galaxies, `.par`). Click one to open
it.

![The Launch Mode home page.](../images/launch.jpg)
*The Launch Mode home page.*

## A tool's page

The tool's picture and status on the left; its actions on the right:

| Button | What it does |
|---|---|
| **Run** | Opens the tool's setup page (below) |
| **Load existing** | Your runs as buttons (SAGE26, MIMIC, DarkSAGE and DustySAGE models; LightSAGE lightcones); click one to open it. SAGEswarm and the tree converter don't have it |
| **Install** | Gets the tool ready (below) |
| **Check for update** | Compares the checkout with GitHub on the button itself; when it's behind, the button becomes **Update** |
| **Clone / Re-clone** | A fresh copy from GitHub, then Install. An existing checkout is moved aside (never deleted); a first clone goes beside your other tools |

Install and Clone run **on their button**: it spins, shows the step it's on
and the latest output line, then says how it went. If something fails, the
button turns red; click it to see the full output.

![A tool's page: its status on the left, its actions on the right.](../images/launch_tool.jpg)
*A tool's page: its status on the left, its actions on the right.*

What **Install** does:

- **SAGE26:** on a first install, `first_run.sh` (makes the folders, downloads
  the mini-Millennium trees); then `make` on every core (at most 4 on a
  cluster login node), falling back to a
  serial build when there's no MPI compiler. On Debian/Ubuntu/WSL the build is
  pointed at the system HDF5.
- **LightSAGE:** the libraries its tools need (CMake, Boost and HDF5, through
  Homebrew on macOS or apt inside WSL), astropy for the photometry (the
  galaxies' light itself comes from SAGE26's SED files), then the two tools, `sage2kdtree` and
  `cli_lightcone`. SAGE itself is never built from LightSAGE: ViSAGE feeds it
  your SAGE26 output. ViSAGE needs its fork at release `visage-12` or later.
  An older checkout, or one of upstream, shows **Update needed**: use
  **Check for update**, then **Update**, then **Install**.
- **SAGEswarm:** its Python packages (`requirements.txt`). It runs SAGE26, so
  it says if SAGE26 still needs installing.
- **DarkSAGE, DustySAGE:** `make` in the checkout.

![Setting up a lightcone. This model has no SAGE26 spectra, so Light is greyed out with a note on how to get them.](../images/launch_setup_lightsage.jpg)
*Setting up a lightcone. This model has no SAGE26 spectra, so Light is greyed out with a note on how to get them.*

![Setting up a SAGEswarm calibration: the observations to match and how hard to search.](../images/launch_setup_swarm.jpg)
*Setting up a SAGEswarm calibration: the observations to match and how hard to search.*


## Setting up a run

**Run** opens the tool's key choices as big buttons:

- **SAGE26:** which simulation (one card per `.par`, with its box, snapshots
  and tree type), the physics switches (described by the `.par`'s own
  comments), and **Run on**: 1 process, or 2, 4, 8 … up to your cores under
  MPI (`mpirun -np N`), each with the memory that run needs. MPI is offered
  when `mpirun` is installed and SAGE26 was built with it; otherwise the row
  says why.
- **LightSAGE:** which model to build from: a SAGE26 model or a MIMIC box
  (see [MIMIC](mimic.md#lightcones)). Models without SAGE26's spectra (a
  run with `MentariSEDOn 1` and `MentariOutput 2`) are greyed out: they can't
  have photometry, so choosing one switches photometry off and the surveys
  with it. Then how much sky and how deep (**SDSS-like patch**, 10° × 5° to
  z = 0.1; **Wide & deeper**, 20° × 5° to z = 0.2; **Deep pencil beam**,
  1° × 1° to z = 2; or **Custom**), the surveys to observe it with, and
  **Light**: **Photometry**, **Emission lines** and **Survey noise**. Under
  **Run**, **Compress** (off) writes a smaller file more slowly, and **Use
  MPI** (off, shown only when the tools were built with MPI) cuts the cone on
  every core. The light itself, dust included, is SAGE26's.
  A DarkSAGE or DustySAGE run is refused.
- **SAGEswarm:** the observations to match (each constraint, grouped), how hard
  to search (particles × iterations, with the number of SAGE26 runs that
  means), and the free parameters from its space file.
- **DarkSAGE, DustySAGE:** no setup page. **Run** goes straight to the
  mini-Millennium trees (see [below](#darksage-and-dustysage)).

SAGE26 and LightSAGE also have **Resolved haloes**: how many particles a halo
needs to count as resolved, 20 (the default), 50 or 100. It sets the
viewer's halo and stellar-mass cuts for every model opened afterwards.

![Setting up a SAGE26 run: the simulation, the physics switches, then the name and Run SAGE26.](../images/launch_setup_sage26.jpg)
*Setting up a SAGE26 run: the simulation, the physics switches, then the name and Run SAGE26.*

**Name** is the run's name, and it *is* its output: SAGE26's `OutputDir` (and a
`.par` of that name when you run), LightSAGE's `OUTDIR`/`OUTFILE`, SAGEswarm's
`OUTPUT_PATH`. If the name already belongs to a model or lightcone, a warning
says running would replace it.

**All settings** shows every value in the file, grouped into sections, with a
search box; on/off values are switches and each value shows its comment from
the file. The setup page and All settings always agree: change something in
either and the other shows it.

## While it runs

The run page shows:

- the stages, an overall progress bar and a few numbers, read from the tool's
  own output (SAGE26's percentage and time left, with a tree branch growing
  as the trees are built; LightSAGE's stages and photometry steps; SAGEswarm's
  rounds as a bar and its particles as circles that fill as each one runs, and
  the best score so far);
- the tool's terminal, with what the run is making beside it: a SAGE26 box
  filling with galaxies, a lightcone filling outwards from the observer, or
  SAGEswarm's newest plot of each constraint;
- **Cancel run**, and when it finishes **Open in Explore** / **Open in Lightcone
  view**, or **Change settings** if it stopped.

The terminal is never narrower than 140 columns (SAGE26 redraws its banner
and progress bar in place, up to 138 columns wide); in a narrow window its
font shrinks, and long lines are cut off at the edge rather than wrapped.

## SAGE26's radial discs and dust

**Radial discs** and **Dust** turn on `DarkSAGEMode` and `DustySAGEMode` at 1, where every other output stays as it is. Their other values are typed in **All settings**, under Discs & dust, with `SaveFullMH` and the yields. Older `.par` files gain the lines when you turn them on.

## Opening a model

Opening a model or lightcone, from any of these pages or from the Launch Mode
menu, restarts ViSAGE on it: the page shows **Opening …** and reloads itself
when it's ready.

## DarkSAGE and DustySAGE

Their code is never changed. **Run** writes a tested `input/millennium.par`
into the checkout, because their sample files don't run as they stand, and
uses SAGE26's mini-Millennium trees, or those DustySAGE ships. If neither is
there, install SAGE26 first. Each run replaces the last.

Both write SAGE's binary format. ViSAGE converts a finished run to
`output/millennium/<name>_0.hdf5`, working out the layout from the checkout's
own header, and then opens it as any other model. To convert a run made
outside ViSAGE:

```bash
python -m visage.io.family_binary --par FILE --header FILE --model DarkSAGE
```

What they add in the viewer:

- **Colour by:** H₂ fraction for both, dust-to-gas ratio for DustySAGE, and
  each model's other fields, which the Filters tab offers too.
- **Radial profile** (DarkSAGE): a button on the selection card that plots
  the selected galaxy's disc.
- **HD:** DarkSAGE discs follow their real radial profiles, and DustySAGE
  dust follows its real dust mass (see
  [HD Galaxy Components](../physics/hd_components.md#darksage-and-dustysage)).
- **Plotting:** the [Plotting](plotting.md) tab works on them.

Photometry isn't part of these models, and LightSAGE refuses their output.

## Where ViSAGE looks for things

The folder you launch from anchors the session:

| What | Where |
|---|---|
| SAGE26, LightSAGE, SAGEswarm checkouts | The launch folder's parent, the launch folder, then your home folder |
| DarkSAGE, DustySAGE, MIMIC checkouts | Beside SAGE26, then as above |
| `.par` files | `<SAGE26>/input/` and `<launch folder>/input/` |
| Models | `<SAGE26>/output/`; `output/`, `outputs/` and `sage_outputs/` in the launch folder, its parent and beside SAGE26; each DarkSAGE or DustySAGE checkout's `output/`; and MIMIC's `output/visage/` |
| Lightcones | `<launch folder>/sage_outputs/` (each build in its own folder) |
| Screenshots, recordings, exports | `<launch folder>/sage_outputs/session_<timestamp>/` |
| Build and run scripts | `~/.visage/` (never inside a tool's checkout) |

## On Windows

The tools build and run Unix programs, so on Windows every install and
run happens inside **WSL** (Windows Subsystem for Linux), automatically:

- If Linux build tools are missing, the home page says so and offers
  **Install Linux build tools** (apt inside WSL, as root, so no password).
- Checkouts stay on your Windows drive; paths are translated both ways
  (`C:\...` ↔ `/mnt/c/...`).
- If WSL isn't installed, the home page says how (`wsl --install` in an
  administrator PowerShell). Opening existing models and lightcones works
  without it.

See [Installation › Windows](../getting_started/installation.md#windows).

## Fixes ViSAGE makes to the LightSAGE tools

ViSAGE's LightSAGE fork carries these fixes as commits. A checkout of
upstream is moved to the fork the next time it's updated; until then ViSAGE
carries the same fixes as patches (in `visage/wizard/patches/lightsage/`).
Each build applies the patches, builds, and takes them out again, so the
checkout stays as it was and only the built tools carry the fixes. A patch
the checkout already includes is skipped.

| Patch | Fixes |
|---|---|
| Rotate spins with the box tiling | When a lightcone tiles copies of the box, each copy's axes are permuted. Positions and velocities were permuted but galaxy spins weren't, so each galaxy's orientation to the observer (its inclination) was wrong. Spins now get the same permutation, with the sign flip an axial vector takes when two axes swap (a mirror). |
| Sort iterator for newer compilers | Newer C++ standard libraries (Xcode / Command Line Tools 27) sort through `it[n]`, which LightSAGE's sort iterator didn't support, so the tools no longer compiled. |

A third patch rotates `SpinGas` and `SpinStars` with the box tiling too. A
fourth lets LightSAGE build cones from models that don't write SAGE26's disc
and bulge star formation rates, cold gas or disc radius (MIMIC's SAGE16 and
HOD): it copies those fields only when the model writes them, and
gives its own `sfr` column (disc plus bulge) only to a model with both. SAGE26
cones are unchanged, field for field.

The tools list the patches they were built with (`bin/visage-patches`, build
output git ignores). When ViSAGE ships a patch the tools don't have, it builds
them again before the next lightcone.

## Closing

The **×** at the top right closes Launch Mode and returns to the model you
had open. Clicking the first step, **Scan Environment**, looks for the tools
again (after installing one outside ViSAGE, say). The **update** button
beside the logo checks PyPI for a newer ViSAGE and installs it.

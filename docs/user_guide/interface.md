# Interface

ViSAGE's browser UI has a top bar, the 3D view, and an icon rail on the right that opens the side panels. Cards and overlays appear over the view when needed.

![The viewer on mini-Millennium at z = 0: the top bar, a cluster's selection card on the left, the Structure panel and the icon rail on the right.](../images/interface.jpg)
*The viewer on mini-Millennium at z = 0: the top bar, a cluster's selection card on the left, the Structure panel and the icon rail on the right.*

## Top bar

From left to right:

| Control | Action |
|---|---|
| ViSAGE (logo) | Open the menu: **Launch Mode** (SAGE26, LightSAGE, SAGEswarm, Setup Wizard), **Session models** (runs opened this session), **Models** (switch the main model), **Overlays** (draw another model in the same box), **Side by side** (add a box beside this one, see [Multi-box](multi_box.md)) and **Close Everything** |
| SAGE26 · LightSAGE · SAGEswarm | Open that Launch Mode tool directly |
| Story Mode | Play or render a story (see [Story Mode](story_mode.md)) |
| Export | Export the galaxy catalogue |
| Fly-through | Fly into the box and orbit groups in turn (click again to stop) |
| Check for updates | Look for a newer ViSAGE |
| Settings | HD quality and memory: presets Low, Medium, High, Crazy or Custom |
| Reverse · Play · Pause · Stop · Loop | Snapshot playback (one pill). Reverse flips the direction, Stop returns to z = 0, Loop carries on past the ends |
| ‹ Snapshot slider › | Step one snapshot, or jump to any |
| Snapshot | The redshift, then snapshot number, scale factor and the Universe's age (the run's own cosmology) |
| HD | HD of the selected galaxy, with its halo gas (the card's HD and Gas buttons work separately) |
| Reset | Back to the default view (the snapshot stays) |
| × | Close ViSAGE |

Playback speed and camera rotation are in the **Record** tab.

## Icon rail and panels

The tabs are a column of icons on the right. Clicking one opens its panel over the view, and clicking it again closes it. Drag a panel by the grip along its top to move it anywhere in the window; double-click the grip to put it back by the rail.

| Tab | Purpose |
|---|---|
| Structure   | About this run; haloes and galaxies on or off, Colour by, colormap and Reverse (colorbar beneath each); Dusty, Dark 'n Dusty and Draw a sample; the Environment filter |
| Filters     | A halo dial and a galaxy dial: pick a property from the menu in the middle and drag the two handles to set its limits, read in real units (10^x and the unit). The ring shows where the haloes or galaxies sit, lit inside the limits; a handle at either end means no limit. Every filter set is listed under the dials (click to show it, × to clear). **Type**, **FFB regime** and **Gas regime** menus; **Find** presets |
| Photometry  | Lightcones, and boxes whose run has SAGE26's SED files: see [Lightcone Mode](lightcone.md#synthetic-photometry-sed) |
| Regions     | Spheres, boxes and slices, with live counts and saved regions |
| Record      | Screenshots (PNG / PDF / JPEG / SVG) and movies (GIF / MOV / PNG frames); playback speed and camera rotation |
| Console     | A real terminal and SAGE command mode; several sessions; pop-out card (see [Console](console.md)) |
| Library     | Screenshots, movies and plots in `sage_library/` and `sage_outputs/`; double-click a row to open it as a floating card |
| Plotting    | SAGE26's diagnostic plots, with observations, for the whole catalogue or any selection (see [Plotting](plotting.md)) |
| Track       | Boxes only: follow a galaxy or halo through the snapshots (see [Navigation](navigation.md#track)) |

The bottom of the rail has **Go**, **Info**, **Focus**, **Isolate** and **Box Centre** (**Observer** in a lightcone). With **HD** and **Reset** in the top bar, they work whichever tab is open (see [Navigation](navigation.md)).

## Multi-box strip

When two or more models are loaded side by side (**Side by side** in the ViSAGE menu), a **box strip** appears at the bottom of the view. Each box is shown as a labelled chip:

- Click a chip, or click inside a box in the view, to make that box **active** (cyan chip)
- All panel controls then target the active box
- **CLR**, on each added box, resets that box to its defaults without affecting others

The box strip is hidden with one model.

## Overlays on the view

| Overlay | When |
|---|---|
| Loading cover     | Dimmed cover while a new model loads from disk |
| Loading snapshots | A card with a progress bar while snapshots load into memory; **Continue now** lets the rest load in the background |
| Warning snackbar  | Top of the view; appears when an action is refused (e.g. an overlay with an incompatible box size) |
| Selection rings   | A cyan ring on the selected galaxy, smaller rings on the rest of its group (merged where they would pile up) |
| Selection card    | Draggable; opened by the rail's **Info** button — properties, group list, Go / Isolate / HD / Gas, browsing (see [Navigation](navigation.md#the-selection-card)) |
| HD build card     | Centre, while an HD model builds: progress and **Cancel** (or Esc) |

Double-click a galaxy in the view to select it (the most massive one under the cursor); open its card with the rail's **Info**.

## Dusty and Dark 'n Dusty

Under Galaxies in the Structure tab, on runs with SAGE26's `DustySAGEMode` and `DarkSAGEMode`. **Dusty** adds a warm glow of each galaxy's cold, hot and CGM dust. **Dark 'n Dusty** lays ellipses over the usual colours, tilted to each galaxy's stellar spin, blue if it's forming stars and amber if not, with a core sized by its bulge and its gas disc at the real size against its stars. It applies with Colour by on Structure.

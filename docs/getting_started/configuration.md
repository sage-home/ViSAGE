# Configuration

ViSAGE reads all simulation parameters directly from the SAGE `.par` file and the run's HDF5 header. No separate config file is needed. HD's quality and memory limit are set with the **Settings** button (cog, top bar), and ViSAGE keeps its session list and scripts in `~/.visage/`.

## CLI options

| Option | Default | Description |
|---|---|---|
| `--par FILE` | — | Path to SAGE .par file. Omit both `--par` and `--lightcone` to start in Launch Mode |
| `--par-dir DIR` | parent of `--par` | Directory to scan for more .par files, listed in the Launch menu's Models, Overlays and Side by side sections |
| `--lightcone FILE` | — | Path to a `cli_lightcone` HDF5 output file — opens the full Explore UI on the lightcone instead of a SAGE box |
| `--snap N` | last snap | Initial snapshot number |
| `--side-by-side NAME` | — | Open this model beside the first, as the Launch menu's **Side by side** section does ([Multi-box](../user_guide/multi_box.md)). Repeat for more. Names as the menu lists them |
| `--port N` | 8080 | Trame server port |
| `--n-jobs N` | up to 4 (desktop); all job CPUs (HPC) | Parallel workers for halo loading. On a desktop, at most 4 with one CPU kept free; on HPC, every CPU of the job's allocation. Also `VISAGE_CPUS` |
| `--memory-gb GB` | 4 | The most memory ViSAGE may use in all, whatever the box size. A box that needs more is refused with what it needs. Also `VISAGE_MEMORY_GB` |
| `--hpc` | off (on in a Slurm job) | HPC mode: in a Slurm job the cap is 85% of the job's memory; elsewhere 20 GB, within 85% of the RAM |
| `--cache-gb GB` | its share of the cap | Memory for cached snapshots, within `--memory-gb`. Also `VISAGE_CACHE_GB` |
| `--perf` | off | Print frame timing (fps, render / encode / between ms, frame size) every few seconds while the view moves. Also `VISAGE_PERF=1` |
| `--gpu MODE` | `auto` | Which GPU renders: `auto` prefers the discrete GPU on a Windows laptop with hybrid graphics; `high` / `low` force the discrete / integrated GPU; `system` leaves the OS default. Also `VISAGE_GPU` |
| `--min-particles N` | 20 (the setup screens' choice) | Resolution: haloes with at least N dark-matter particles are kept, and galaxies from the stellar mass where 90% of centrals live in such haloes, worked out per snapshot (per redshift shell in a lightcone) |
| `--min-halo-mass MSUN` | — | A fixed halo mass floor (M☉), instead of `--min-particles` |
| `--min-stellar-mass MSUN` | — | A fixed stellar mass floor (M☉), instead of `--min-particles` |
| `--max-halos N` | none | Optional downsample ceiling for haloes per snapshot |
| `--no-browser` | off | Open no browser (a remote machine or a job) |
| `--prepare` | — | With `--par`: the run's heavy work once, for a batch job: halo index, galaxy cache and every snapshot's crowding. Viewing it after only reads |
| `--index` | — | With `--par`: only the halo index and galaxy cache |
| `--bench` | — | With `--par`: time loading and drawing, stage by stage, with no browser (`--bench-out FILE`, `--bench-parts LIST`) |
| `--validate` | — | Compare the run and/or a cone (`--validate-cone FILE`) with survey data; report to `--validate-out FILE` |
| `--validate-cone FILE` | — | With `--validate`: the lightcone to check |
| `--validate-out FILE` | — | With `--validate`: where to write the report (PDF) |
| `--diagnose` | — | Check the GPU, frame times and the browser; writes `visage_diagnostics.txt` |
| `--render STORY` | — | With `--par`: play a story (its JSON file, or the title of one in `sage_stories/`) frame by frame into an MP4, with its text drawn in, then exit |
| `--render-out FILE` | `<story>.mp4` | With `--render`: the movie, or with `--render-stills` the folder (`<story>_stills`) |
| `--render-stills` | off | With `--render`: one PNG of each scene instead of a movie |
| `--render-size WxH` | 1920x1080 | With `--render`: the frame size |
| `--render-fps N` | 30 | With `--render`: frames a second |
| `--render-quality Q` | `high` | With `--render`: `draft`, `standard`, `high` or `max` (the Record tab's presets) |
| `--mcp` | — | Let an AI assistant drive ViSAGE (MCP over stdio). Needs `pip install "sage-viewer[ai]"` |
| `--version` | — | Print the version |

## Environment variables

| Variable | Effect |
|---|---|
| `VISAGE_MEMORY_GB` | Same as `--memory-gb` |
| `VISAGE_CACHE_GB` | Same as `--cache-gb` |
| `VISAGE_GPU` | Same as `--gpu` |
| `VISAGE_PERF=1` | Same as `--perf` |
| `VISAGE_CPUS` | How many CPUs parallel work uses (instead of the 4-CPU desktop limit) |
| `VISAGE_JPEG_QUALITY` | JPEG quality of the frames sent to the browser, 50–100 (default 95) |
| `VISAGE_HD=1` | Allow HD even when OpenGL runs on the CPU (slow) |

The mass cuts follow the simulation's resolution (its particle mass) rather than one number for every run. The particles a resolved halo needs (20, 50 or 100; default 20) are chosen under **Resolved haloes** on the SAGE26 and LightSAGE setup screens, and kept for every model opened afterwards.

Galaxies have no display cap: every galaxy passing the mass floor is loaded. Snapshots fill the cache in the background, nearest the one on screen first, as far as the memory cap allows. A box of more than 4 million galaxies and haloes opens drawing a sample that follows the camera; screenshots, plots and exports always use every galaxy.

## Par file fields used

ViSAGE reads the following fields from the `.par` file:

| Field | Used for |
|---|---|
| `OutputDir` | Locating SAGE HDF5 galaxy output |
| `FileNameGalaxies` | Galaxy output file base name |
| `FirstFile` / `LastFile` | Range of tree files to read |
| `SimulationDir` | Directory containing the merger tree files |
| `TreeName` | Base name of tree files (e.g. `trees_063`) |
| `TreeType` | Tree format (e.g. `lhalo_binary`, `lhalo_hdf5`, `gadget4_hdf5`) |
| `PartMass` | Particle mass: sets the resolution mass cuts (`--min-particles`) |
| `FileWithSnapList` | Scale factor list file |
| `LastSnapShotNr` | Number of snapshots |
| `Hubble_h` | Unit conversion |
| `BoxSize` | Camera framing and zoom-to-box |

## Performance tuning

For interactive use on a laptop with miniMillennium:

```bash
visage --par input/millennium.par \
  --max-halos 30000 \
  --min-halo-mass 1e11 \
  --n-jobs 4
```

For a big run on a cluster, do the heavy work once as a batch job, then
view it (HPC mode turns on by itself inside a Slurm job):

```bash
visage --prepare --par run.par
visage --par run.par --no-browser
```

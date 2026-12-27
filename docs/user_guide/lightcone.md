# Lightcone Mode

Lightcone Mode opens a [LightSAGE](https://github.com/MBradley1985/LightSAGE) `cli_lightcone` HDF5 output — a flat catalogue of galaxies spanning a range of redshifts along an observer's line of sight — in the **exact same Explore UI** as a SAGE box: same toolbar, navigation panel (every colour-by mode), info panel, and gaussian-splat rendering.

See [Launch Mode → Setting up a run](launch_mode.md#setting-up-a-run) for how to build a lightcone from a SAGE26 model.

![An SDSS-like cone from micro-Uchuu, opened with --lightcone.](../images/lightcone_view.jpg)
*An SDSS-like cone from micro-Uchuu, opened with --lightcone.*

## Opening a lightcone

```bash
visage --lightcone /path/to/lightcone.h5
```

Or, in Launch Mode, click **Open in Lightcone view** when a build finishes, or pick it under LightSAGE's **Load existing** or the home page's **Load a previous model**. Or pick it from the **Session models** list (see below) if you've opened it before. The page shows **Opening …** and reloads itself when ViSAGE is ready.

## What gets loaded

Every SAGE field carried in the flat lightcone file is read into a full galaxy snapshot — so every Structure tab colour-by mode (stellar mass, sSFR, cold gas, B/T, …) works exactly as it does for a SAGE box. Host haloes are built from the galaxies with `Type == 0` (centrals).

A lightcone is a single static point cloud (it already spans every redshift at once), not a per-snapshot simulation — so there's no background snapshot preloading and no per-model output-directory scan.

## The snapshot slider is a redshift/time cut

Unlike a SAGE box, where the slider selects one snapshot to display, in Lightcone Mode the slider:

- only spans the snapshots actually **present in the cone** (not the full 0–63 range of the underlying simulation)
- **removes** galaxies nearer than the selected point (lower redshift), keeping everything farther away (higher redshift)
- shows the **full cone** when pulled to its maximum (the default on load)

Drag it inward from the maximum to peel away the near side of the cone and see what's left at higher redshift.

## Synthetic photometry (SED)

The galaxies' light is SAGE26's own: a SAGE26 run with `MentariSEDOn 1`
and `MentariOutput 2` writes each galaxy's magnitudes (`Mag_*`), dust and
spectra, and LightSAGE carries them into the cone. The photometry stage
observes those spectra at each galaxy's redshift, through the survey's filters
and the intergalactic medium; the rest-frame magnitudes and colours are
SAGE26's `Mag_*`. Without SAGE26's SED there are no magnitudes, spectra or
mock images, and the tab says why.

If the lightcone was built with photometry (see
[Launch Mode → Setting up a run](launch_mode.md#setting-up-a-run)), the
**Photometry** tab has three views, chosen by the buttons at its top:
**Photometry** (a false-colour **image builder**, and the spectrum below it),
**Image** (mock images) and **Survey** (survey catalogues).

Photometry is its **own independent layer**, separate from the galaxies, with
its own **Visible** checkbox and **Opacity** slider. It's hidden by default;
ticking **Visible** shows it and hides the normal galaxies by default so the
image reads cleanly (unticking it brings them back). Because it's a separate
layer you can view it however you like — re-enable the galaxies (Structure
tab) to overlay both, or keep them off for the photometry image on its own.
Galaxies with no flux in the stacked filters are simply not drawn.

When shown, it draws the galaxies as Rvir-sized gaussian splats painted from a
**stack** of the filters you tick in the **Bands** list. Filters are
named by survey ("SDSS g", "2MASS Ks", "IRAC 3.6 µm") and listed blue to red,
observed frame first; SDSS r is the default. Each filter is
tinted a representative colour — UV/`u` violet, `g` green, `r`/`i`/`z` and the
near-/mid-IR bands (J, H, K, WISE) deepening reds — and scaled by the galaxy's
brightness in that band; the ticked filters are summed into an additive
false-colour composite. Tick one filter for a single-band image, or several to
build a multi-band colour image; **mass-to-light** (`M*/L`) entries can be
stacked the same way. A colour-swatch legend shows the current stack.

![The Photometry view with SDSS g, r and i stacked, and their legend.](../images/lightcone_photometry.jpg)
*The Photometry view with SDSS g, r and i stacked, and their legend.*

On a cone without SAGE26's SED the tab shows a short note on how to make one.

### Mock images

The **Image** view makes a survey image of the sky around the selected
galaxy, or the cone's brightest galaxy if none is selected: what one of the
LightSAGE surveys would record. Each galaxy is drawn as its disk and bulge at
its own size, inclination and colours, blurred by the survey's seeing on its
pixel grid. The controls:

| Control | What it does |
|---|---|
| **Survey** | Which survey. Only surveys whose filters the cone has are offered |
| **Field** | ½′ to 30′ a side (5′ by default), kept under 2400 pixels a side |
| **Add sky noise** | The survey's sky noise (on) |
| **Background galaxies** | Adds the galaxies of a deeper cone beside this one, from the same box with the same bands (none by default). Only the cone's own galaxies are on the sky otherwise, so a shallow cone looks sparser than the real sky |
| **Random patch of sky** | Centres the image on a random point of the cone's sky instead of a galaxy, a new one each time |
| **Subtract sky brightness** | Sets the sky to black (on) |
| **Add real stars** | Adds real Milky Way stars (off): SAGE26 doesn't make stars |
| **Add intracluster stars** | SAGE26's intracluster stars (shown when the cone has them) |
| **Image format** | PNG, JPEG or PDF |

**Create mock image** makes it. The image opens in a Library card and is
saved in the session folder in the chosen format and as a FITS file (one
band per extension, in nanomaggies, with a WCS); a PDF also gets a PNG for
the Library. The method and survey numbers are in
[Lightcone photometry → Mock images](../physics/photometry.md#mock-images).

![An SDSS (gri) mock image of the selected galaxy, opened as a card.](../images/lightcone_mock.jpg)
*An SDSS (gri) mock image of the selected galaxy, opened as a card.*

### Spectra

**Make spectrum** (in the Photometry tab) makes the
selected galaxy's spectrum as it would be observed: f<sub>ν</sub> in µJy
against observed wavelength, with rest wavelength along the top. It is
SAGE26's own spectrum (its Mentari post-processing, carried into the cone by
LightSAGE), observed the way the cone's photometry was, so the catalogue's own
magnitudes, marked as circles, sit on it. The stars' light without dust
(SAGE26's young and old stars) is drawn too. It passes through the intergalactic medium and starts at
the rest-frame Lyman limit. The plot opens in a Library card and is saved in
`sage_library/spectra/` as a PNG and a CSV table (rest and observed
wavelength, the flux of each part, and the rest-frame L<sub>ν</sub>). A card
shows what is being done and how far it has got, with a Cancel button. The
spectrum takes a moment. Spectra are made in a separate worker process, so
the viewer stays responsive while one builds. The cone needs SAGE26's spectra
(`MentariOutput 2`) and the run's scale-factor list on disk.

![A massive cone galaxy in HD, with jets and halo gas, beside the spectrum Make spectrum opened.](../images/lightcone_spectra.jpg)
*A massive cone galaxy in HD, with jets and halo gas, beside the spectrum Make spectrum opened.*


In a box, the Photometry tab's spectrum is SAGE26's as it wrote it: rest
frame, at 10 pc, with its `Mag_*` marked.

## Camera

Resetting the camera frames the cone **horizontally, centred and zoomed in**,
showing it end to end (rather than the cubic-box framing used for a SAGE box) —
this is also the initial view on load, framed to your window once the page
has opened.

The **go-to-centre** button (▶ centre icon) doesn't use a box centre in
Lightcone Mode — instead it stands you at the **observer** (the coordinate
origin) looking **outward** along the cone, with the sky spread horizontally,
as if gazing out into the lightcone.

## Session models

The Launch-Mode dropdown (SAGE-logo button, top-left of the toolbar) lists
every box and lightcone opened so far this session under **Session models**,
with a box or telescope icon marking the kind and the currently active one
highlighted. Click any entry to jump straight back to it — a quick relaunch
on the same port — so loading a SAGE box after a lightcone (or vice versa)
never loses track of what you had open.

This list is persisted across relaunches in `~/.visage/session_models.json`.

## Things that don't apply in Lightcone Mode

A lightcone has no periodic box and isn't tied to a single SAGE parameter
file, so a few Explore-mode features that assume a box don't apply:

- Multi-model overlay / side-by-side comparison (a lightcone is always the sole loaded model)
- Tracking (the Track tab isn't shown)
- The `.par`-derived cosmology display (cosmology is read from the lightcone's copied SAGE header instead)

## Survey catalogues

The **Survey** view in the Photometry tab selects the galaxies a real survey
would from the cone: choose the **Selection** (SDSS Main Galaxy Sample or
GAMA II) and the **Catalogue format** (FITS or CSV), then **Export
catalogue**. The catalogue has Petrosian and fibre magnitudes in every band
with disk and bulge photometry. `python -m
visage.sed.survey` does the same from the command line. A cone that stops short
of a survey's depth gives a lower limit on its counts: GAMA needs z ≈ 0.5.

Exports also give each galaxy's `group` and `group_n`, from the group finder of
Van Kempen et al. (2024, 2025), and the note scores those groups against the
cone's true haloes.

## Mock spectroscopy

```
python -m visage.sed.spectroscopy --input cone.h5 --survey sdss_main --output spectra.fits
```

**Make fibre spectra** in the Survey view (shown for the SDSS Main selection) runs the same thing in its own process.
This writes SDSS Main fibre spectra and what's measured from them. The first
extension is the catalogue; `FLUX`, `LOGLAM` and `SIGMA` hold the spectra. About
2,000 galaxies take under a minute. The spectra carry the HII regions' emission
lines (H-alpha, H-beta, [OII], [OIII], [NII], [SII]) through each galaxy's dust,
the disk's share inside the fibre, so the cone needs its emission lines on. A
fibre mixes SAGE26's disk and bulge, so it can't show gradients within either;
noise comes from real faint SDSS spectra, sky lines included, without each
galaxy's own shot noise; and Balmer lines aren't corrected for stellar
absorption.

# Galaxies

## Source

Galaxy data is read from the SAGE HDF5 output (`model_0.hdf5`; an MPI run writes one `model_<rank>.hdf5` per rank, and ViSAGE reads them together). Each file has one HDF5 group per snapshot: `Snap_0`, `Snap_1`, … up to the run's last snapshot (`Snap_63` for Millennium).

## Fields loaded by ViSAGE

| HDF5 field | Type | Raw units | Viewer units |
|---|---|---|---|
| `Posx`, `Posy`, `Posz` | float32 | h⁻¹ Mpc | h⁻¹ Mpc |
| `StellarMass` | float32 | 10¹⁰ M☉/h | M☉ (×1e10/h) |
| `Mvir` | float32 | 10¹⁰ M☉/h | kept raw for masking |
| `SfrDisk` + `SfrBulge` | float32 | M☉ yr⁻¹ | summed → total SFR (`StarFormationRate` when the file has no disk/bulge split) |
| `Type` | int32 | — | 0=central, 1+=satellite |

Derived quantity: `sSFR = (SfrDisk + SfrBulge) / StellarMass` in yr⁻¹.

## Galaxy types

| Type value | Meaning |
|---|---|
| 0 | Central galaxy — sits at the potential minimum of its FOF group |
| 1 | Satellite — orbiting within another halo |
| 2+ | Orphan satellite — lost its subhalo, tracked by SAGE26 merger timer |

In `type` colour mode, centrals are shown in Blues and satellites in Reds, each shaded by stellar mass.

## Mass floor

The stellar mass floor follows the simulation's resolution: per snapshot, the stellar mass from which 90% of central galaxies live in haloes of at least 20 particles (or 50 or 100: **Resolved haloes** on the setup screens, or `--min-particles`). Galaxies with `Mvir = 0` are also excluded (they have no associated halo). A fixed floor can be set with `--min-stellar-mass`.

## SAGE26 output format reference

The full SAGE HDF5 schema is documented in the [SAGE26 output reference](https://github.com/MBradley1985/SAGE26). The table above lists what ViSAGE needs to place and cut galaxies. It reads many more, and every other per-galaxy field in the file is offered in colour-by, filters, plots and the selection card, with the units the file gives.

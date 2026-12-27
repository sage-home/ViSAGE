# Colour modes and colormaps

![Galaxies coloured by stellar mass, haloes hidden, with the galaxy Colour by menu open.](../images/colour_by.jpg)
*Galaxies coloured by stellar mass, haloes hidden, with the galaxy Colour by menu open.*

## Halo colour modes

Selectable from the Structure tab:

| Mode | Scalar | Range |
|---|---|---|
| Halo mass (Mvir) | log₁₀(Mvir / M☉)   | 10 – 15 |
| Virial radius (Rvir) | log₁₀(Rvir / h⁻¹ Mpc)  | -1.5 – 0.5 |
| Virial velocity (Vvir) | log₁₀(Vvir / km s⁻¹) | 1.5 – 3 |
| Maximum circular velocity (Vmax) | log₁₀(Vmax / km s⁻¹), when the run has it | 1.5 – 3 |

## Galaxy colour modes

**Structure** comes first; every other mode follows alphabetically. The main ones:

| Mode | Scalar | Range |
|---|---|---|
| Stellar mass | log₁₀(M★ / M☉)     | 8 – 12.5 |
| Specific star formation rate (sSFR) | log₁₀(sSFR / yr⁻¹)   | −14 – −8 |
| Star formation rate (SFR) | log₁₀(SFR / M☉ yr⁻¹) | −3 – 2 |
| Cold gas     | log₁₀(M_cold / M☉)  | 7 – 11.5 |
| Bulge mass   | log₁₀(M_bulge / M☉)| 7 – 12 |
| Bulge-to-total ratio (B/T) | bulge_mass ÷ stellar_mass | 0 – 1 |
| Black hole mass | log₁₀(M_BH / M☉)   | 4 – 10 |
| Intracluster stars | log₁₀(M_ICS / M☉)  | 6 – 12 |
| Stellar age  | mass-weighted stellar age | 0 – 14 Gyr |
| Colour g − r (rest) | SAGE26's `Mag_g − Mag_r` (MentariSEDOn) | 0 – 0.9 mag |
| Colour u − r (rest) | SAGE26's `Mag_u − Mag_r` (MentariSEDOn) | 0.8 – 2.8 mag |
| Galaxy type  | Central (Blues) / Satellite (Reds) | — |
| Structure    | Multi-layer composition — see below | — |

The menu also offers every other SAGE26 property the run has: CGM, hot, HI, H₂ and ejected gas, outflow rate and mass loading, cooling and heating, disc and bulge radii, merger and instability bulges, disc and bulge SFR and their metallicities, the metals in each reservoir, and any further fields found in the file. A mode the run has no field for isn't listed.

The inline colorbar beneath each Colour by menu shows the current mode's range and colormap. The two colours are offered when the run has SAGE26's SED (its magnitudes in g, r and u); their ranges span the blue cloud to the red sequence (Strateva et al. 2001; Baldry et al. 2004).

## Structure mode

A more physically suggestive galaxy rendering. For each galaxy:

* a blue cold-gas envelope, sized by `ColdGas`
* a green CGM shell and a red hot-atmosphere shell, each drawn only for galaxies that carry that mass (a galaxy with both gets both)
* inside a Focus region only, a pale-blue disc (`StellarMass − BulgeMass`) and an amber bulge (`BulgeMass`)

The gas shells and the bulge are single colours: mass sets their brightness and size. All layers share the galaxy's radius (see Point sizing), so the overall size matches the other modes. With Dark 'n Dusty on, disc ellipses are drawn over these colours.

## Colormaps

27 colormaps are available in both the halo and galaxy colormap menus. The **Reverse** box beside each menu flips the colormap (e.g. Viridis runs yellow to purple):

**Sequential**
: Viridis, Plasma, Inferno, Magma, Cividis, Turbo, Blues, Purples, Greens, Oranges, Reds, Greys, YlOrRd, YlGnBu, BuPu, Hot, Cool, Bone, Copper

**Diverging**
: Coolwarm, RdBu, Seismic, Spectral, BrBG

**Cyclic / qualitative**
: Twilight, Jet, Rainbow

Some modes fix the colours, so the colormap and Reverse are greyed out:

* haloes coloured by **Halo mass (Mvir)**;
* galaxies coloured by **Structure** or **Galaxy type**.

## Point sizing

Splats are rendered in **world coordinates** (h⁻¹ Mpc) via `vtkPointGaussianMapper`'s per-point scale array — so when the camera zooms in they grow on screen, and when it zooms out they shrink.

* Haloes: 0.15 – 1.5 h⁻¹ Mpc, scaled by log₁₀ Mvir from 10 to 15
* Galaxies: the virial radius of the galaxy's own subhalo (from Mvir where Rvir is missing), at least 0.02 h⁻¹ Mpc. Under **Draw a sample**, each galaxy drawn is enlarged to stand for the ones it replaces.

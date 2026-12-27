# Multi-Box Comparison

ViSAGE can display two or more SAGE models side by side in a single view, each rendered as an independent simulation box.

![Two mini-Millennium models side by side: millennium (left, active) and millennium_vanilla (right), with the box strip along the bottom.](../images/multibox.jpg)
*Two mini-Millennium models side by side: millennium (left, active) and millennium_vanilla (right), with the box strip along the bottom.*

## Loading a second box

Open the ViSAGE menu (the logo, top left). Under **Side by side**, click a model (shown as "⊞ name"). The menu lists the other `.par` files found next to yours (or in `--par-dir`). The new box appears to the right of the existing one, along +x with a small gap. Repeat to add more boxes (up to four is practical). From the command line, `--side-by-side NAME` does the same.

![The ViSAGE menu: Launch Mode, session models, then the models found for the Models, Overlays and Side by side sections.](../images/launch_menu.jpg)
*The ViSAGE menu: Launch Mode, session models, then the models found for the Models, Overlays and Side by side sections.*

## The box strip

When more than one box is loaded, a **box strip** appears at the bottom of the view. Each box is shown as a chip with its name and snapshot:

| Element | Meaning |
|---|---|
| Cyan chip | The **active** box — all panel controls target this box |
| Grey chip | Idle box — renders independently but is not the control target |
| **CLR** button | On each added box: reset that box to its defaults (last snapshot, filters, colours) without affecting others |

Click a chip, or click inside a box in the view, to make it active.

## Per-box independence

Each box has its own:

- Current snapshot
- Filter settings (stellar mass, Mvir, sSFR, …)
- Colour by mode, colormap and Reverse
- Layer visibility

## Shared state

- All boxes share a single camera — panning and zooming applies to all.
- The Record tab's **Rotate** menu is greyed out with more than one box.

## Removing a box

In the ViSAGE menu, under **Side by side**, click the loaded model again ("✓ name") to remove it.

## Overlays

**Overlays**, in the same menu, draws another compatible model in the same box instead of beside it ("+ name" to add, "✓ name" to remove).

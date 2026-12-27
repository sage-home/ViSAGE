# Console

The **Console** tab is a terminal inside the viewer. It runs on the machine that runs ViSAGE, so its working directory and environment are wherever you launched `visage` from — including a remote compute node.

![SAGE command mode after two commands.](../images/console.jpg)
*SAGE command mode after two commands.*

## Modes

Two buttons at the top of the tab switch mode:

| Mode | Button | What it is |
|---|---|---|
| **Terminal** (default) | `>_` | Your own login shell |
| **SAGE command mode** | **SAGE** | Short phrases that drive the viewer; prompt `cmd>` |

In SAGE command mode, type `exit`, `quit` or `terminal` to go back to the terminal.

## Terminal

The terminal is a real shell (`$SHELL -l` on macOS and Linux; PowerShell on Windows), so colour, cursor control and interactive programs (`vim`, `top`, `less`, …) work as in any terminal.

`python`, `python3`, `pip` and `pip3` run the Python that runs ViSAGE, so its packages (h5py, numpy, scipy, matplotlib, …) are there. It is a separate process: it can read your files, but not the viewer itself.

The red **×** under the terminal ends that shell and switches the session to SAGE command mode.

## SAGE command mode

One-line commands, without shell or Python syntax. Type the command and press Enter (or **Run**); **Clear** empties the history.

| Phrase | Action |
|---|---|
| `show only clusters` | Show only galaxies in clusters |
| `go to halo 42` | Fly to halo 42 (and select its central) |
| `go to galaxy N` | Fly to the galaxy with GalaxyIndex N |
| `snap 30` / `z 2` | Go to snapshot 30, or the snapshot nearest z = 2 |
| `play` / `pause` / `speed 2` | Playback |
| `rotate cw 30` / `rotate off` | Orbit the camera at 30°/s, or stop |
| `galaxy info` | Open the selection card with every property listed |
| `colour galaxy by sfr` | Change Colour by |
| `switch to NAME` / `overlay NAME` | Switch the main model, or overlay another |
| `screenshot` | Take a screenshot |
| `help` | List every command |

## Several sessions

Click **+** next to the session chips at the top to open another console. Each session has its own shell, working directory, environment, mode and command history. Close a session with the **×** on its chip (shown when there is more than one). Every shell is closed when the viewer exits.

## Pop-out

**Pop-out** opens the active session in a floating card over the view, in either mode. Drag its title bar to move it, drag a corner to resize it, or use its maximise button. Closing the card (×) doesn't affect the session.

# Recording

The **Record** tab captures screenshots and movies directly from the viewer.

![The Record tab: screenshot formats, then the movie settings.](../images/record.jpg)
*The Record tab: screenshot formats, then the movie settings.*

## Screenshots

| Setting | Options |
|---|---|
| File format | PNG · PDF · JPEG · SVG (any number on; each is saved). PNG is on by default |
| File name | Optional; otherwise a timestamp |

Click **Take Screenshot** (or press Enter in the file-name field) to save. All files go into one session folder (see Output folder).

## Movies

| Setting | Options |
|---|---|
| File name | Optional; otherwise a timestamp |
| Capture | **Whole window** (default): the ViSAGE tab exactly as you see it, with panels, top bar and cards. **View only**: the 3D view alone, cropped to the part the side panel leaves clear. While **Draw a sample** is on, Capture stays on View only, so the movie has every galaxy |
| Quality | Draft · Standard · High (default) · Maximum (see below) |
| FPS | 1 – 60 (default 10) |
| Resolution | View only: Native (1×) · High (2× window) · Ultra (4× window) |
| Speed | Playback speed: a preset (0.1× to 5×) or any value typed in, 0.01× to 100× |
| Rotate | Camera orbit (greyed out with boxes side by side): a preset (clockwise or anticlockwise, 15 / 30 / 60 ° s⁻¹) or any rate typed in, 0.1 to 720 ° s⁻¹ (negative or "ccw" for anticlockwise, "off" to stop) |
| Output format | GIF · MOV (H.264) · PNG sequence (any number on; GIF by default). **Loop GIF forever** (on by default) makes a GIF repeat |

Click **Start**, then **Stop** when done. The movie is encoded and saved to the session folder.

### Whole window

With **Whole window** the browser records the tab. On Start it asks once whether ViSAGE may record this tab; choose the tab and **Allow**. Everything on screen is recorded as it happens, including opening or closing panels. Stop with the **Stop** button or the browser's own *Stop sharing*. The video is sent to ViSAGE and turned into the chosen formats, which needs `ffmpeg`.

This works in Chrome, Edge and other Chromium browsers. Firefox and Safari ask you to pick a window or screen instead of the tab. If the browser can't record, use **View only**.

### Quality

| Quality | Window bitrate | Size | Frame JPEG | MOV (H.264 CRF) |
|---|---|---|---|---|
| Draft | 6 Mbit/s | half | 85 | 28 |
| Standard | 12 Mbit/s | full | 90 | 23 |
| High | 25 Mbit/s | full | 95 | 18 |
| Maximum | 50 Mbit/s | full | 100 | 12 |

"Full" is the screen's own pixels: on a Retina display a whole-window recording is twice the window's size. Use Draft for small GIFs.

### ffmpeg

MOV output and Whole window recordings need `ffmpeg` in your `PATH` (or the `imageio-ffmpeg` package). On HPC clusters:

```bash
module load ffmpeg
```

## Output folder

All screenshots and movies for a session are saved to `sage_outputs/session_<time>/` in the folder you started ViSAGE in. The folder is made at the first save. The tab shows the last file saved (**Last:**). Use the **Library** tab to browse and re-open saved files.

## Library

See [Library](library.md) for how to view, open, and manage recorded files.

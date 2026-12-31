# Tonnetz Paths

Draw chord progressions on a triangular map and hear them on a rotating torus.
The complete instrument is in [index.html](index.html). No build, server, account or internet connection is needed to play.

## First minute

1. Download and unzip the source, then open **index.html** in a modern browser. Start at low volume.
2. With **Draw path** active, tap inside the gold C major triangle. Tap across its horizontal edge for C minor. Listen for E moving to E♭.
3. Press **Play path**. Set the tempo in beats per minute and try **Loop**. One chord lasts one beat.
4. Switch to **Torus** for playback. Return to the flat map with **Draw path**. Turn drawing off to hear individual notes.

## Save and reopen a composition

Give the path a title and select **Save file**. Keep the downloaded `.tonnetz.json` file. On any device with this version of the instrument, choose **Open file**, select the saved file and press **Play path**. Cancel the replacement prompt if you want to save the current path first.

Saving is manual. Reloading clears the current session. Each file stores up to 10,000 steps with their exact grid positions, title, tempo and loop setting. Volume stays local. The app reads files on your device and never uploads them. Files contain editable chord data, not audio recordings.

## How it works

A grid point (x, y) has pitch class (3x + 4y) modulo 12, with C as zero. Four minor thirds or three major thirds return to the same pitch class. Identifying both pairs of repeating edges yields a torus with 12 vertices and 24 chord triangles. Projected distances on the doughnut can be distorted. SVG draws the map and Web Audio synthesizes each sound locally.

## Reproduce the checks

Playing needs only the HTML. For development use Python 3.12 with Chromium or Google Chrome on Linux. From the repository root run

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python tests/smoke.py
```

If no system browser is available, run `.venv/bin/python -m playwright install chromium` first. The test checks the offline page, oscillator pitches and playback controls. Listen manually to assess sound quality.

## Recreate the lesson video

On Linux install FFmpeg with libx264 and AAC, and DejaVu Sans fonts (Ubuntu packages ffmpeg and fonts-dejavu-core). Use the same virtual environment. Run in a fresh working directory at the repository root. Existing preview.jpg, notes.wav and The-Tonnetz.mp4 will be overwritten.

```sh
.venv/bin/python -m pip install -r video/requirements.txt
.venv/bin/python video/render.py test
.venv/bin/python video/render.py
```

The first render makes a preview sheet. The second creates the 87-second video. Keep rendered media in release attachments. Reserve Git LFS for large assets that need version history.

## Project records

See [contributing](CONTRIBUTING.md), [conduct](CODE_OF_CONDUCT.md), [security](SECURITY.md) and [citation](CITATION.cff).
No open-source license has been selected. Obtain permission before redistributing.

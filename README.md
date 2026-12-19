# Pixel Ruler

Measure the width and height of objects on Ubuntu Desktop with two draggable
rulers that share a zero point. The transparent center lets you interact with
the app underneath.

![Pixel Ruler set to 450 by 200 pixels](preview.png)

## Install

Download `pixel-ruler_1.0.0_all.deb` from **Releases** or build it from source
using the instructions below. In the directory containing the package, run

```sh
sudo apt install ./pixel-ruler_1.0.0_all.deb
```

Open **Pixel Ruler** from the app menu or run `pixel-ruler`.
To uninstall, run `sudo apt remove pixel-ruler`.

## Measuring

Drag either dark ruler to align its inner corner with the top-left of an object.
Drag the orange ends to the opposite edges to read the width and height.
Each arm starts at zero and resizes down to 100 px. For shorter distances,
use the ticks at 5 px intervals. Click × or press Escape to quit.

Measurements use desktop pixels. At 100% display scaling these match physical
pixels. At higher scaling a desktop pixel spans multiple physical pixels.
On Wayland, the desktop may ignore the request to stay above other windows.

## Development

Run `./build-deb.sh` to rebuild the package. To run directly from source,
install `python3-gi-cairo` and `gir1.2-gtk-3.0`, then run `./ruler.py`.

Run `python3 test_ruler.py` to check the scale and transparent area without a display.

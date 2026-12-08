# ASCII Mandelbrot Viewer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Render the famous Mandelbrot fractal as ASCII art in your terminal — zoom into any region and watch the infinite detail appear.

## Features

- Real Mandelbrot-set math, no image libraries
- Zoom and pan with --zoom, --cx and --cy
- Adjustable resolution and iteration count
- Gradient shading from ' ' to '@'

## How to Run

```bash
python3 ascii_mandelbrot_viewer.py --help
python3 ascii_mandelbrot_viewer.py --width 70 --height 30 --zoom 1
```

## Example Output

```
                          ........::--@................
                  .........::::-@@@@@-::..........
              .......::--@@@@@@@@@@@@@@@--::.......
            ...:-@@@@@@@@@@@@@@@@@@@@@@@@@@@-:...
              .......::--@@@@@@@@@@@@@@@--::.......
```

## Author

**Shabd Vyas** — Junior AI Engineer

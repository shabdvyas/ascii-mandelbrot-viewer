"""ASCII Mandelbrot Viewer - render the Mandelbrot set as ASCII art."""
import argparse, sys

CHARS = " .:-=+*#%@"

def mandelbrot(width=70, height=30, cx=-0.5, cy=0.0, zoom=1.0, max_iter=60):
    lines = []
    for row in range(height):
        line = []
        for col in range(width):
            x0 = cx + (col / width - 0.5) * (3.5 / zoom)
            y0 = cy + (row / height - 0.5) * (2.0 / zoom)
            x, y, it = 0.0, 0.0, 0
            while x * x + y * y <= 4 and it < max_iter:
                x, y = x * x - y * y + x0, 2 * x * y + y0
                it += 1
            line.append(CHARS[0] if it == max_iter else CHARS[1 + it * (len(CHARS) - 2) // max_iter])
        lines.append("".join(line))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description="Render the Mandelbrot set in ASCII.")
    p.add_argument("--width", type=int, default=70, help="Output width (default 70)")
    p.add_argument("--height", type=int, default=30, help="Output height (default 30)")
    p.add_argument("--zoom", type=float, default=1.0, help="Zoom factor (default 1.0)")
    p.add_argument("--cx", type=float, default=-0.5, help="Centre x (default -0.5)")
    p.add_argument("--cy", type=float, default=0.0, help="Centre y (default 0.0)")
    p.add_argument("--iterations", type=int, default=60, help="Max iterations (default 60)")
    args = p.parse_args()
    print(mandelbrot(args.width, args.height, args.cx, args.cy, args.zoom, args.iterations))
    return 0

if __name__ == "__main__":
    sys.exit(main())

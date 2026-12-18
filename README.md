# Fractal Drawer

A desktop app for building pictures out of fractals, written in Python with Tkinter and Turtle.

Pick a fractal, click anywhere on the canvas to place it, and layer as many as you like into one picture.

## Features
- **10 fractals:** fractal tree, Koch snowflake, Sierpiński triangle, dragon curve, Hilbert curve, Cantor set, spiral, Lévy C curve, hexagonal fractal and fern
- **Settings:** recursion depth, colour and drawing speed for each fractal
- **Click to place:** choose where each fractal starts on the canvas
- **Save as image:** export the canvas to a PNG
- **Stop and clear:** stop a long drawing part-way, or wipe the canvas

## Design
Every fractal is a subclass of a shared `BaseFractal` class, which handles the recursion depth and stopping. Each subclass only implements its own `draw_pattern` method, so adding a new fractal takes one small class.

## Run it
Requires Python 3 with Tkinter, plus Pillow for saving images.

```bash
pip install pillow
python3 project.py
```

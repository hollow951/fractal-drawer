#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
import turtle
import random, math, time, os

# --- Global persistent objects ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_screen = None
_t = None
_marker = None
_start_pos = (0, -200)
_drawing_in_progress = False
_stop_flag = False

# -------------------- Base Fractal --------------------
class BaseFractal:
    def __init__(self, t, depth):
        self.t = t
        self.depth = depth

    def draw(self):
        """Wrapper with exception handling and stop check"""
        try:
            self.draw_pattern(self.depth)
        except turtle.Terminator:
            print("[WARN] Drawing terminated by user.")
        except RecursionError:
            print("[ERROR] Too much recursion, fractal depth too high!")
        except Exception as e:
            print(f"[ERROR] Unexpected drawing error: {e}")

    def draw_pattern(self, depth):
        """To be overridden by subclasses"""
        raise NotImplementedError("Subclasses must implement draw_pattern()")

    def should_stop(self):
        return _stop_flag or self.depth == 0


# -------------------- Fractal Implementations --------------------
class TreeFractal(BaseFractal):
    def draw_pattern(self, depth):
        global _stop_flag
        if _stop_flag or depth == 0:
            return
        self.t.forward(100 * (0.7 ** (self.depth - depth)))
        self.t.left(30)
        TreeFractal(self.t, self.depth).draw_pattern(depth - 1)
        self.t.right(60)
        TreeFractal(self.t, self.depth).draw_pattern(depth - 1)
        self.t.left(30)
        self.t.backward(100 * (0.7 ** (self.depth - depth)))


class KochFractal(BaseFractal):
    def draw_pattern(self, depth):
        for _ in range(3):
            self.draw_koch_snowflake(depth)
            self.t.right(120)

    def draw_koch_snowflake(self, depth, length = 300):
        global _stop_flag
        if _stop_flag or depth == 0:
            self.t.forward(length)
            return
        length /= 3
        KochFractal(self.t, depth - 1).draw_koch_snowflake(depth - 1, length)
        self.t.left(60)
        KochFractal(self.t, depth - 1).draw_koch_snowflake(depth - 1, length)
        self.t.right(120)
        KochFractal(self.t, depth - 1).draw_koch_snowflake(depth - 1, length)
        self.t.left(60)
        KochFractal(self.t, depth - 1).draw_koch_snowflake(depth - 1, length)

class SierpinskiFractal(BaseFractal):
    def draw_pattern(self, depth, length = 300):
        global _stop_flag
        if _stop_flag:
            return
        if depth == 0:
            for _ in range(3):
                self.t.forward(length)
                self.t.left(120)
        else:
            SierpinskiFractal(self.t, depth - 1).draw_pattern(depth - 1, length/2)
            self.t.forward(length/2)
            SierpinskiFractal(self.t, depth - 1).draw_pattern(depth - 1, length/2)
            self.t.backward(length/2)
            self.t.left(60)
            self.t.forward(length/2)
            self.t.right(60)
            SierpinskiFractal(self.t, depth - 1).draw_pattern(depth - 1, length/2)
            self.t.left(60)
            self.t.backward(length/2)
            self.t.right(60)


class DragonFractal(BaseFractal):
    def draw_pattern(self, depth, sign=1, length = 200):
        global _stop_flag
        if _stop_flag:
            return
        if depth == 0:
            self.t.forward(length)
        else:
            self.t.right(45 * sign)
            self.draw_pattern(depth - 1, 1, length/(2**0.5))
            self.t.left(90 * sign)
            self.draw_pattern(depth - 1, -1, length/(2**0.5))
            self.t.right(45 * sign)


class HilbertFractal(BaseFractal):
    def draw_pattern(self, depth, angle=90):
        length = 300 / (2 ** self.depth)
        global _stop_flag
        if _stop_flag or depth == 0:
            return
        self.t.right(angle)
        self.draw_pattern(depth - 1, -angle)
        self.t.forward(length)
        self.t.left(angle)
        self.draw_pattern(depth - 1, angle)
        self.t.forward(length)
        self.draw_pattern(depth - 1, angle)
        self.t.left(angle)
        self.t.forward(length)
        self.draw_pattern(depth - 1, -angle)
        self.t.right(angle)


class CantorFractal(BaseFractal):
    def draw_pattern(self, depth, length = 400):
        global _stop_flag
        if _stop_flag or depth == 0:
            return
        self.t.forward(length)
        self.t.backward(length)
        self.t.right(90)
        self.t.penup()
        self.t.forward(20)
        self.t.left(90)
        self.t.pendown()
        CantorFractal(self.t, depth - 1).draw_pattern(depth - 1, length/3)
        self.t.penup()
        self.t.forward(length*2/3)
        self.t.pendown()
        CantorFractal(self.t, depth - 1).draw_pattern(depth - 1, length/3)
        self.t.penup()
        self.t.backward(length*2/3)
        self.t.left(90)
        self.t.forward(20)
        self.t.right(90)
        self.t.pendown()


class SpiralFractal(BaseFractal):
    def draw_pattern(self, depth, length=60):
        global _stop_flag
        if _stop_flag or depth == 0:
            return
        self.t.forward(length)
        self.t.left(30)
        SpiralFractal(self.t, depth - 1).draw_pattern(depth - 1, length * 0.9)


class LevyFractal(BaseFractal):
    def draw_pattern(self, depth, length=200):
        global _stop_flag
        if _stop_flag:
            return
        if depth == 0:
            self.t.forward(length)
        else:
            self.t.left(45)
            LevyFractal(self.t, depth - 1).draw_pattern(depth - 1, length / math.sqrt(2))
            self.t.right(90)
            LevyFractal(self.t, depth - 1).draw_pattern(depth - 1, length / math.sqrt(2))
            self.t.left(45)


class HexagonalFractal(BaseFractal):
    def draw_pattern(self, depth, length=100):
        global _stop_flag
        if _stop_flag:
            return
        if depth == 0:
            for _ in range(6):
                self.t.forward(length)
                self.t.left(60)
        else:
            for _ in range(6):
                HexagonalFractal(self.t, depth - 1).draw_pattern(depth - 1, length / 3)
                self.t.forward(length)
                self.t.left(60)


class FernFractal(BaseFractal):
    def draw_pattern(self, depth, length=60):
        global _stop_flag
        if _stop_flag or depth == 0:
            return
        self.t.forward(length)
        self.t.left(30)
        FernFractal(self.t, depth - 1).draw_pattern(depth - 1, length * 0.5)
        self.t.right(60)
        FernFractal(self.t, depth - 1).draw_pattern(depth - 1, length * 0.5)
        self.t.left(30)
        self.t.backward(length)


# -------------------- Fractal Drawer --------------------
class FractalDrawer:
    FRACTAL_MAP = {
        "Fractal Tree": TreeFractal,
        "Koch Snowflake": KochFractal,
        "Sierpinski Triangle": SierpinskiFractal,
        "Dragon Curve": DragonFractal,
        "Hilbert Curve": HilbertFractal,
        "Cantor Set": CantorFractal,
        "Fractal Spiral": SpiralFractal,
        "Levy C Curve": LevyFractal,
        "Hexagonal Fractal": HexagonalFractal,
        "Barnsley Fern": FernFractal
    }

    def __init__(self, t):
        self.t = t

    def draw_fractal(self, name, depth):
        global _stop_flag
        _stop_flag = False
        try:
            cls = self.FRACTAL_MAP.get(name)
            if not cls:
                raise ValueError(f"Unknown fractal type: {name}")
            fractal = cls(self.t, depth)
            if name == "Fractal Tree" or name == "Barnsley Fern":
                _t.setheading(90)
            fractal.draw()
        except ValueError as ve:
            print(f"ERR: {ve}")
        except Exception as e:
            print(f"ERR: Failed to draw fractal: {e}")
        finally:
            print("INFO: Drawing completed or stopped.")



# -------------------- POSITION --------------------
def set_start_pos_from_click():
    global _start_pos, _screen, _t, _marker

    if _screen is None:
        _screen = turtle.Screen()
        _screen.title("Fractal Canvas")
        _screen.bgcolor("white")

    if _t is None:
        _t = turtle.Turtle()
    _t.hideturtle()

    if _marker is None:
        _marker = turtle.Turtle()
        _marker.hideturtle()
        _marker.penup()
        _marker.color("red")

    hint = turtle.Turtle(visible=False)
    hint.penup()
    hint.setpos(0, 200)
    hint.color("gray")
    hint.write("Click anywhere to set new start position", align="center", font=("Arial", 12, "normal"))

    def onclick(x, y):
        global _start_pos
        _start_pos = (x, y)
        _marker.clear()
        _marker.setpos(x, y)
        _marker.dot(8)
        hint.clear()
        _screen.onscreenclick(None)

    _screen.onscreenclick(onclick)

def is_screen_alive():
    global _screen
    try:
        return _screen is not None and _screen.cv.winfo_exists()
    except Exception:
        return False
    
# -------------------- DRAW --------------------
def draw_fractal(fractal_name, depth, color, speed):
    global _screen, _t, _marker, _start_pos, _stop_flag, _drawing_in_progress

    if _drawing_in_progress:
        print("[INFO] Drawing already in progress — ignoring extra click.")
        return
    _drawing_in_progress = True
    _stop_flag = False

    if not is_screen_alive():
        print("[INFO] Recreating turtle screen...")
        try:
            _screen = turtle.Screen()
            _screen.title("Fractal Canvas")
            _screen.bgcolor("white")
            _t = None
            _marker = None
        except Exception as e:
            messagebox.showerror("Error", f"Could not recreate screen: {e}")
            _drawing_in_progress = False
            return

    _screen.onscreenclick(None)
    if _t is None:
        _t = turtle.Turtle()
        _t.hideturtle()
    
    if _marker is None:
        _marker = turtle.Turtle()
        _marker.hideturtle()
        _marker.penup()
        _marker.color("red")

    # Speed control
    if speed >= 10:
        _screen.tracer(False)
    else:
        _screen.tracer(True)
        _t.speed(speed)

    _t.penup()
    _t.setpos(_start_pos)
    _t.setheading(0)
    _t.color(color)
    _t.pendown()

    try:
        drawer = FractalDrawer(_t)
        drawer.draw_fractal(fractal_name, depth)
    except Exception as e:
        print(f"[ERROR] Unexpected drawing issue: {e}")
    finally:
        if speed >= 10:
            _screen.update()
            _screen.tracer(True)
        if _marker:
            _marker.clear()
        _drawing_in_progress = False

# -------------------- SAVE / CLEAR --------------------
from PIL import ImageGrab
def save_canvas():
    if _screen is None:
        messagebox.showwarning("No Canvas", "No drawing to save yet!")
        return
    try:
        x1 = _screen.cv.winfo_rootx()
        y1 = _screen.cv.winfo_rooty()
        x2 = x1 + _screen.cv.winfo_width()
        y2 = y1 + _screen.cv.winfo_height()

        filename = f"fractal_{time.strftime('%H%M%S')}.png"
        save_path = os.path.join(BASE_DIR, filename)

        ImageGrab.grab(bbox=(x1, y1, x2, y2)).save(save_path)
        messagebox.showinfo("Saved", f"Saved as {filename}")
    except Exception as e:
        messagebox.showerror("Error", f"Could not save: {e}")


def clear_canvas():
    global _t, _marker
    if _t: _t.clear()
    if _marker: _marker.clear()

def stop_drawing():
    global _stop_flag, _drawing_in_progress
    _stop_flag = True
    _drawing_in_progress = False
    print("[INFO] Drawing stopped.")

# -------------------- TKINTER APP --------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Fractal Generator")
        self.geometry("560x420")
        self.resizable(False, False)
        self.frames = {}
        for F in (MenuPage, SettingsPage, AboutPage):
            frame = F(self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        self.show_frame(MenuPage)

    def show_frame(self, page):
        self.frames[page].tkraise()

class MenuPage(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        tk.Label(self, text="FRACTAL GENERATOR", font=("Arial", 22, "bold")).pack(pady=30)
        tk.Button(self, text="Start / Settings", font=("Arial", 14), width=20,
                  command=lambda: master.show_frame(SettingsPage)).pack(pady=8)
        tk.Button(self, text="Save Canvas", font=("Arial", 14), width=20, command=save_canvas).pack(pady=8)
        tk.Button(self, text="About", font=("Arial", 14), width=20,
                  command=lambda: master.show_frame(AboutPage)).pack(pady=8)
        tk.Button(self, text="Quit", font=("Arial", 14), width=20, command=master.quit).pack(pady=8)

class SettingsPage(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        tk.Label(self, text="Settings", font=("Arial", 18, "bold")).pack(pady=8)

        frame = tk.Frame(self)
        frame.pack(pady=6)

        tk.Label(frame, text="Fractal Type:", font=("Arial", 12)).grid(row=0, column=0, padx=6, pady=6)
        self.fractal_choice = tk.StringVar(value="Fractal Tree")
        self.menu = ttk.Combobox(frame, textvariable=self.fractal_choice,
            values=["Fractal Tree","Koch Snowflake","Sierpinski Triangle","Dragon Curve",
                    "Hilbert Curve","Cantor Set","Fractal Spiral","Levy C Curve",
                    "Hexagonal Fractal","Barnsley Fern"], state="readonly", width=28)
        self.menu.grid(row=0, column=1, padx=6, pady=6)

        tk.Label(frame, text="Depth:", font=("Arial", 12)).grid(row=1, column=0, padx=6, pady=6)
        self.depth_var = tk.IntVar(value=4)
        tk.Spinbox(frame, from_=1, to=9, textvariable=self.depth_var, width=6).grid(row=1, column=1, padx=6, pady=6, sticky="w")

        tk.Label(frame, text="Speed:", font=("Arial", 12)).grid(row=2, column=0, padx=6, pady=6)
        self.speed_var = tk.IntVar(value=5)
        tk.Scale(frame, from_=1, to=10, orient="horizontal", variable=self.speed_var, length=180).grid(row=2, column=1, padx=6, pady=6, sticky="w")

        tk.Label(frame, text="Color:", font=("Arial", 12)).grid(row=3, column=0, padx=6, pady=6)
        self.color = "#000000"
        tk.Button(frame, text="Choose Color", command=self.pick_color).grid(row=3, column=1, padx=6, pady=6, sticky="w")

        tk.Button(self, text="Set Position", font=("Arial", 12), command=set_start_pos_from_click).pack(pady=6)
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=6)
        tk.Button(btn_frame, text="Draw Fractal", font=("Arial", 14, "bold"),
                command=self.draw_fractal, width=12).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Stop Drawing", font=("Arial", 14),
                command=stop_drawing, width=12, fg="red").pack(side="left", padx=4)
        tk.Button(self, text="Clear Canvas", font=("Arial", 12), command=clear_canvas).pack(pady=6)
        tk.Button(self, text="Back to Menu", font=("Arial", 12), command=lambda: master.show_frame(MenuPage)).pack(pady=8)

    def pick_color(self):
        color = colorchooser.askcolor(title="Pick a color")[1]
        if color:
            self.color = color

    def draw_fractal(self):
        fractal = self.fractal_choice.get()
        depth = self.depth_var.get()
        color = self.color
        speed = self.speed_var.get()
        draw_fractal(fractal, depth, color, speed)

class AboutPage(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        tk.Label(self, text="About Fractal Generator Pro", font=("Arial", 16, "bold")).pack(pady=12)
        text = (
            "Fractal Generator visualizes recursive patterns using Tkinter and Turtle.\n\n"
            "Features:\n"
            "- 10 fractal types\n"
            "- Custom color and speed\n"
            "- Persistent window\n"
            "- Click-to-set start position\n"
            "- Manual Clear & Save controls\n\n"
            "Designed for creativity and learning."
        )
        tk.Label(self, text=text, justify="left", wraplength=520).pack(pady=8)
        tk.Button(self, text="Back to Menu", font=("Arial", 12),
                  command=lambda: master.show_frame(MenuPage)).pack(pady=12)

if __name__ == "__main__":
    app = App()
    app.mainloop()
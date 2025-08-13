# -*- coding: utf-8 -*-
"""
Created on Wed Aug 13 15:32:56 2025

@author: MelanieLeonard
"""

import tkinter as tk
import math

class Ruler:
    def __init__(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)  # No borders
        self.root.wm_attributes("-topmost", True)

        self.orientation = "horizontal"
        self.line_thickness = 50  # tall enough for nice hearts
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()

        # Canvas for drawing
        self.canvas = tk.Canvas(self.root, highlightthickness=0, bg="#E6CCFF")  # pastel purple
        self.canvas.pack(fill="both", expand=True)

        self.set_geometry()
        self.draw_ruler()

        # Bindings
        self.root.bind("<B1-Motion>", self.move_window)  # Drag
        self.root.bind("<Button-3>", self.toggle_orientation)  # Right-click to toggle
        self.root.bind("<Escape>", lambda e: self.root.destroy())  # Esc to quit

        self.root.mainloop()

    def set_geometry(self):
        """Set ruler position and size."""
        if self.orientation == "horizontal":
            self.root.geometry(f"{self.screen_width}x{self.line_thickness}+0+{self.screen_height//2}")
        else:
            self.root.geometry(f"{self.line_thickness}x{self.screen_height}+{self.screen_width//2}+0")
        self.canvas.config(width=self.root.winfo_width(), height=self.root.winfo_height())

    def move_window(self, event):
        """Drag ruler along its axis."""
        x, y = event.x_root, event.y_root
        if self.orientation == "horizontal":
            self.root.geometry(f"{self.screen_width}x{self.line_thickness}+0+{y}")
        else:
            self.root.geometry(f"{self.line_thickness}x{self.screen_height}+{x}+0")

    def toggle_orientation(self, event=None):
        """Switch between horizontal and vertical ruler."""
        self.orientation = "vertical" if self.orientation == "horizontal" else "horizontal"
        self.set_geometry()
        self.draw_ruler()

    def draw_ruler(self):
        """Draw pastel ruler background, border, and hearts."""
        self.canvas.delete("all")
        pastel_purple = "#E6CCFF"
        dark_purple = "#800080"

        # Background with border
        self.canvas.create_rectangle(
            0, 0, self.canvas.winfo_width(), self.canvas.winfo_height(),
            fill=pastel_purple, outline=dark_purple, width=3
        )

        # Hearts along the length
        if self.orientation == "horizontal":
            for x in range(25, self.screen_width, 60):
                self.draw_heart(x, self.line_thickness // 2, 14, dark_purple)
        else:
            for y in range(25, self.screen_height, 60):
                self.draw_heart(self.line_thickness // 2, y, 14, dark_purple)

    def draw_heart(self, cx, cy, size, color):
        """Draw a smooth full heart shape."""
        points = []
        steps = 100
        for t in range(steps + 1):
            angle = 2 * math.pi * t / steps  # full loop
            x = size * 16 * math.sin(angle) ** 3
            y = -size * (13 * math.cos(angle) - 5 * math.cos(2 * angle) -
                         2 * math.cos(3 * angle) - math.cos(4 * angle))
            points.append((cx + x * 0.05, cy + y * 0.05))

        flat_points = [coord for point in points for coord in point]
        self.canvas.create_polygon(flat_points, fill=color, outline=color, smooth=True)

if __name__ == "__main__":
    Ruler()
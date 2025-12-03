import tkinter as tk
import math

def draw_meter(canvas, percent):
    canvas.delete("all")

    # Colors
    bg_color = "black"
    border_color = "#444"
    fill_color = "green" if percent < 40 else "yellow" if percent < 70 else "red"
    
    canvas.create_oval(40, 40, 260, 260, outline=border_color, width=4)
    
    # Arc for stress level
    angle = (percent / 100) * 360
    canvas.create_arc(40, 40, 260, 260, start=90, extent=-angle, fill=fill_color, outline=fill_color)

    # Glow circle
    glow = canvas.create_oval(90, 90, 210, 210, fill=bg_color, outline="")
    
    # Text
    canvas.create_text(150, 140, text=f"{int(percent)}%", fill="white", font=("Arial", 26, "bold"))
    status = "Calm 😌" if percent < 40 else "Balanced 😐" if percent < 70 else "Stressed 😣"
    canvas.create_text(150, 200, text=status, fill="white", font=("Arial", 14, "bold"))

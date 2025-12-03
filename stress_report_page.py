import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random

def open_report_page():
    win = tk.Toplevel()
    win.title("Stress Report Dashboard")
    win.geometry("600x400")
    win.configure(bg="#0B0C10")

    tk.Label(win, text="STRESS REPORT", fg="#66FCF1",
             bg="#0B0C10", font=("Arial Black", 16)).pack(pady=10)

    # dummy graph for now
    fig = Figure(figsize=(5,2.5), dpi=100)
    plot1 = fig.add_subplot(111)
    x = list(range(10))
    y = [random.randint(40,100) for _ in x]
    plot1.plot(x, y, color="#66FCF1")
    plot1.set_title("Stress History")
    plot1.set_xlabel("Session")
    plot1.set_ylabel("Stress %")

    canvas = FigureCanvasTkAgg(fig, master=win)
    canvas.draw()
    canvas.get_tk_widget().pack()

    tk.Button(win, text="Close", bg="#66FCF1", fg="black",
              font=("Arial", 12), command=win.destroy).pack(pady=10)

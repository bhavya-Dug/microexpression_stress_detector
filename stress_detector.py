import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random

# ---------------- PAGE 1: Main Dashboard ----------------
class StressDetectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Stress Detector Pro — Dashboard")
        self.root.geometry("1000x600")
        self.root.configure(bg="black")

        self.cap = cv2.VideoCapture(0)
        self.stress_history = []

        # Title
        tk.Label(
            root, text="AI STRESS DETECTOR",
            fg="#00FFBF", bg="black",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        # Video Display
        self.video_label = tk.Label(root, bg="black")
        self.video_label.pack()

        # Stress Gauge
        self.gauge_label = tk.Label(root, text="0%", fg="white", bg="black", font=("Arial", 22, "bold"))
        self.gauge_label.pack(pady=10)

        # Stress History Plot
        self.fig, self.ax = plt.subplots(figsize=(5, 2))
        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas.get_tk_widget().pack()

        # Next Button
        self.next_button = tk.Button(
            root, text="Next → Insights", command=self.open_insights_page,
            bg="#00FFBF", fg="black", font=("Arial", 12, "bold"), relief="raised"
        )
        self.next_button.pack(pady=15)

        self.update_video()

    def update_video(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
            img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(img)
            imgtk = ImageTk.PhotoImage(image=img)
            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)

            # Random stress level (for simulation)
            stress_level = random.randint(40, 100)
            self.gauge_label.config(text=f"{stress_level}%  Stressed")

            # Update history
            self.stress_history.append(stress_level)
            if len(self.stress_history) > 20:
                self.stress_history.pop(0)

            # Plot
            self.ax.clear()
            self.ax.plot(self.stress_history, color="#00FFBF", linewidth=2)
            self.ax.set_title("Stress History", color="#00FFBF")
            self.ax.set_ylim(0, 100)
            self.ax.set_facecolor("black")
            self.fig.patch.set_facecolor("black")
            self.ax.tick_params(colors="white")
            self.canvas.draw()

        self.root.after(500, self.update_video)

    def open_insights_page(self):
        self.cap.release()
        self.root.destroy()
        InsightsPage()


# ---------------- PAGE 2: Insights Page ----------------
class InsightsPage:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Stress Insights — AI Detector")
        self.root.geometry("900x500")
        self.root.configure(bg="black")

        tk.Label(
            self.root, text="STRESS INSIGHTS",
            fg="#00FFBF", bg="black",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        insights = (
            "🧠 Stress Summary:\n\n"
            "• Your average stress level today was around 78%.\n"
            "• High stress detected between 10:00 AM – 11:30 AM.\n"
            "• Try deep breathing or short breaks every 30 minutes.\n\n"
            "💡 Tip: Hydrate and rest your eyes if you work on screens."
        )

        tk.Label(
            self.root, text=insights,
            fg="white", bg="black", justify="left",
            font=("Arial", 14)
        ).pack(pady=10)

        tk.Button(
            self.root, text="← Back to Dashboard",
            command=self.back_to_dashboard,
            bg="#00FFBF", fg="black",
            font=("Arial", 12, "bold")
        ).pack(pady=20)

        self.root.mainloop()

    def back_to_dashboard(self):
        self.root.destroy()
        main()


# ---------------- START APP ----------------
def main():
    root = tk.Tk()
    app = StressDetectorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

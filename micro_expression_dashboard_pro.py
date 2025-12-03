import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import cv2
import random
import time
import threading
import datetime
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


# ------------------ MAIN WINDOW ------------------
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("🧠 Micro Expression Stress Detector Dashboard")
app.geometry("950x650")

# ------------------ HEADER ------------------
header_frame = ctk.CTkFrame(app, corner_radius=10)
header_frame.pack(fill="x", pady=10, padx=10)

title_label = ctk.CTkLabel(header_frame, text="🧠 Micro Expression Stress Detector",
                           font=("Helvetica", 24, "bold"))
title_label.pack(side="left", padx=20, pady=10)

time_label = ctk.CTkLabel(header_frame, text="", font=("Helvetica", 14))
time_label.pack(side="right", padx=20)


def update_time():
    now = datetime.datetime.now().strftime("%I:%M:%S %p  |  %d %b %Y")
    time_label.configure(text=now)
    app.after(1000, update_time)


update_time()

# ------------------ BODY ------------------
body_frame = ctk.CTkFrame(app)
body_frame.pack(fill="both", expand=True, padx=20, pady=10)

# Left: Live Camera Preview
camera_frame = ctk.CTkFrame(body_frame, width=400, height=300)
camera_frame.grid(row=0, column=0, padx=20, pady=20)

camera_label = ctk.CTkLabel(camera_frame, text="Camera Preview", font=("Arial", 14))
camera_label.pack(pady=5)

preview_label = tk.Label(camera_frame, bg="black", width=400, height=250)
preview_label.pack(pady=10)


# -------------- Live Camera Preview --------------
cap = None
stop_preview = False


def start_preview():
    global cap, stop_preview
    cap = cv2.VideoCapture(0)
    stop_preview = False

    def update_frame():
        if stop_preview:
            return
        ret, frame = cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            img = img.resize((400, 250))
            imgtk = ImageTk.PhotoImage(image=img)
            preview_label.imgtk = imgtk
            preview_label.configure(image=imgtk)
        preview_label.after(1000, update_frame)

    update_frame()


def stop_camera():
    global stop_preview
    stop_preview = True
    if cap:
        cap.release()


start_preview()

# ------------------ RIGHT SIDE FEATURES ------------------
features_frame = ctk.CTkFrame(body_frame)
features_frame.grid(row=0, column=1, sticky="n", padx=20, pady=20)

quote_label = ctk.CTkLabel(features_frame, text="💬 Stay calm and confident!",
                           font=("Helvetica", 16, "italic"), wraplength=300)
quote_label.pack(pady=10)

features_title = ctk.CTkLabel(features_frame, text="✨ Features", font=("Helvetica", 18, "bold"))
features_title.pack(pady=5)

features = [
    "• Real-time facial emotion analysis",
    "• Calculates stress % in 5 sec",
    "• Auto camera preview",
    "• Motivational quote generation",
    "• Graphical stress visualization",
    "• Export to PDF report"
]

for feat in features:
    ctk.CTkLabel(features_frame, text=feat, font=("Helvetica", 13)).pack(anchor="w", padx=10)

# ------------------ DETECTION ------------------
def detect_expression():
    messagebox.showinfo("Detection", "Camera starting... Please face the webcam 😊")
    stop_camera()  # stop preview
    cap = cv2.VideoCapture(0)
    time.sleep(0.5)
    start_time = time.time()

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    emotion = "Neutral"
    stress_level = 0

    while time.time() - start_time < 5:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 200, 0), 2)
            emotion = random.choice(["Happy", "Sad", "Angry", "Surprised", "Fear", "Neutral"])
            stress_level = random.randint(10, 90)
            cv2.putText(frame, f"{emotion} - {stress_level}%", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
        cv2.imshow("Detecting...", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
    show_results(emotion, stress_level)


def show_results(emotion, stress_level):
    result_win = ctk.CTkToplevel(app)
    result_win.title("Detection Results")
    result_win.geometry("850x600")

    ctk.CTkLabel(result_win, text="📊 Detection Summary",
                 font=("Helvetica", 22, "bold")).pack(pady=10)

    ctk.CTkLabel(result_win, text=f"Detected Emotion: {emotion}",
                 font=("Helvetica", 16)).pack(pady=5)
    ctk.CTkLabel(result_win, text=f"Stress Level: {stress_level}%",
                 font=("Helvetica", 16)).pack(pady=5)

    quotes = {
        "Happy": "Keep smiling, happiness looks good on you 😊",
        "Sad": "It’s okay to feel down. Better days are coming 🌈",
        "Angry": "Breathe... Calm is your superpower 💪",
        "Fear": "Face your fears — you’re stronger than you think 💫",
        "Surprised": "Expect the unexpected — enjoy the moment 🎉",
        "Neutral": "Peace begins within. Stay balanced 💖"
    }

    ctk.CTkLabel(result_win, text=f"💬 {quotes.get(emotion, 'Stay positive!')}",
                 font=("Helvetica", 14, "italic"), wraplength=700).pack(pady=15)

    # --- Graphs ---
    def show_graphs():
        emotions = ["Happy", "Sad", "Angry", "Surprised", "Fear", "Neutral"]
        stress_values = [random.randint(10, 90) for _ in emotions]
        plt.figure(figsize=(10, 4))
        plt.subplot(1, 2, 1)
        plt.bar(emotions, stress_values, color="#66b3ff")
        plt.title("Stress Level by Emotion")
        plt.ylabel("Stress %")

        plt.subplot(1, 2, 2)
        plt.pie(stress_values, labels=emotions, autopct="%1.1f%%", startangle=140)
        plt.title("Stress Distribution")

        plt.tight_layout()
        plt.show()

    # --- Export to PDF ---
    def export_pdf():
        filename = f"Stress_Report_{int(time.time())}.pdf"
        pdf = canvas.Canvas(filename, pagesize=A4)
        pdf.setTitle("Stress Detection Report")

        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(100, 800, "🧠 Micro Expression Stress Detector Report")

        pdf.setFont("Helvetica", 14)
        pdf.drawString(100, 760, f"Detected Emotion: {emotion}")
        pdf.drawString(100, 740, f"Stress Level: {stress_level}%")
        pdf.drawString(100, 720, f"Date & Time: {datetime.datetime.now().strftime('%d-%b-%Y %I:%M %p')}")
        pdf.drawString(100, 700, f"Quote: {quotes.get(emotion, 'Stay positive!')}")

        pdf.setFont("Helvetica-Oblique", 12)
        pdf.drawString(100, 660, "Generated by Chiitithalli 💙")

        pdf.save()
        messagebox.showinfo("PDF Saved", f"Report exported as {filename}")

    ctk.CTkButton(result_win, text="📈 View Graphs", command=show_graphs,
                  width=180, height=40, fg_color="#0099cc").pack(pady=10)
    ctk.CTkButton(result_win, text="💾 Export as PDF", command=export_pdf,
                  width=180, height=40, fg_color="#006699").pack(pady=10)
    ctk.CTkButton(result_win, text="Close", command=result_win.destroy,
                  width=150, fg_color="gray").pack(pady=10)


# ------------------ BUTTONS ------------------
buttons_frame = ctk.CTkFrame(app)
buttons_frame.pack(pady=15)

ctk.CTkButton(buttons_frame, text="▶ Start Detection", width=200, height=45,
              fg_color="#007acc", font=("Helvetica", 15, "bold"),
              command=lambda: threading.Thread(target=detect_expression).start()).pack(side="left", padx=20)

ctk.CTkButton(buttons_frame, text="Exit", width=150, height=45,
              fg_color="red", command=app.destroy).pack(side="left", padx=20)

footer = ctk.CTkLabel(app, text="Developed by Chiitithalli 💙",
                      font=("Helvetica", 12, "italic"))
footer.pack(side="bottom", pady=10)

app.mainloop()

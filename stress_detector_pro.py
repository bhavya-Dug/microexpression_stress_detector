import tkinter as tk
from tkinter import messagebox
import cv2
import time
from deepface import DeepFace
import matplotlib.pyplot as plt

# ---------- Helper Functions ----------
def get_suggestion(emotion):
    suggestions = {
        "happy": "You look happy 😄! Keep spreading positivity!",
        "sad": "You seem sad 😔. Take a short walk or listen to music 🎶",
        "angry": "You appear angry 😤. Take a deep breath, relax 💆‍♀️",
        "fear": "You look anxious 😟. Everything will be fine ❤️",
        "surprise": "You seem surprised 😮. Hope it’s something nice!",
        "neutral": "You seem calm 😌. Stay focused and relaxed 🌿"
    }
    return suggestions.get(emotion, "Stay positive and take care 💖")

def emotion_to_stress(emotion):
    stress_map = {
        "happy": 10,
        "neutral": 30,
        "surprise": 40,
        "sad": 70,
        "fear": 80,
        "angry": 90
    }
    return stress_map.get(emotion, 50)

# ---------- Detection Function ----------
def start_detection():
    messagebox.showinfo("Camera", "Camera will open now. Please stay still for 5 seconds 😊")
    cap = cv2.VideoCapture(0)
    time.sleep(5)
    ret, frame = cap.read()

    if not ret:
        messagebox.showerror("Error", "Unable to capture image from webcam!")
        cap.release()
        return

    try:
        # Analyze emotion using DeepFace
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        emotion = result[0]['dominant_emotion']
        stress_level = emotion_to_stress(emotion)
        suggestion = get_suggestion(emotion)

        # Display on OpenCV window
        cv2.putText(frame, f"Emotion: {emotion.capitalize()}", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        cv2.putText(frame, f"Stress: {stress_level}%", (30, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 100, 0), 2)
        cv2.putText(frame, suggestion, (30, 130),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        cv2.imshow("Stress Detection Result", frame)
        cv2.waitKey(3000)

        # Update dashboard
        result_label.config(text=f"Emotion: {emotion.capitalize()} | Stress: {stress_level}%")
        suggestion_label.config(text=f"💬 {suggestion}")

        # Show graph
        show_graph(emotion, stress_level)

    except Exception as e:
        messagebox.showerror("Error", f"Error analyzing emotion: {e}")

    finally:
        cap.release()
        cv2.destroyAllWindows()

# ---------- Graph Function ----------
def show_graph(emotion, stress):
    emotions = ["Happy", "Neutral", "Surprise", "Sad", "Fear", "Angry"]
    stress_values = [10, 30, 40, 70, 80, 90]

    plt.figure(figsize=(7, 4))
    bars = plt.bar(emotions, stress_values, color=["#9be7ff"] * 6)

    # Highlight detected emotion
    detected_index = emotions.index(emotion.capitalize()) if emotion.capitalize() in emotions else -1
    if detected_index != -1:
        bars[detected_index].set_color("#ff6f61")

    plt.title(f"Detected Emotion: {emotion.capitalize()} | Stress Level: {stress}%", 
              fontsize=12, fontweight='bold')
    plt.xlabel("Emotions")
    plt.ylabel("Stress %")
    plt.ylim(0, 100)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

# ---------- Dashboard UI ----------
root = tk.Tk()
root.title("🧠 Micro Expression Stress Detector Dashboard")
root.geometry("700x500")
root.config(bg="#b3d9ff")

title = tk.Label(root, text="🧠 Micro Expression Stress Detector", 
                 font=("Arial", 18, "bold"), bg="#b3d9ff", fg="#003366")
title.pack(pady=15)

features_title = tk.Label(root, text="✨ Features:", 
                          font=("Arial", 14, "bold"), bg="#b3d9ff", fg="#003366")
features_title.pack(pady=5)

features = tk.Label(root, text=(
    "• Detects real-time facial emotion\n"
    "• Calculates stress percentage\n"
    "• Shows motivational quote 💬\n"
    "• Displays stress graph 📊\n"
    "• Simple & user-friendly dashboard 😊"
), font=("Arial", 12), bg="#b3d9ff", fg="#004466", justify="left")
features.pack(pady=5)

start_btn = tk.Button(root, text="Start Detection", command=start_detection,
                      font=("Arial", 14, "bold"), bg="#0066cc", fg="white", width=20)
start_btn.pack(pady=25)

result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), 
                        bg="#b3d9ff", fg="#003366")
result_label.pack(pady=10)

suggestion_label = tk.Label(root, text="", font=("Arial", 12), 
                            bg="#b3d9ff", fg="#004d00", wraplength=550)
suggestion_label.pack(pady=10)

footer = tk.Label(root, text="Stay calm and confident 💪", 
                  font=("Arial", 10, "italic"), bg="#b3d9ff", fg="#333333")
footer.pack(side="bottom", pady=10)

root.mainloop()

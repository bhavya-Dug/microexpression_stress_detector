import cv2
import numpy as np
import random

class StressAnalyzer:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        self.smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml")
        self.stress_score = 50

    def analyze(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        smile_detected = False

        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            smiles = self.smile_cascade.detectMultiScale(roi_gray, 1.7, 20)
            if len(smiles) > 0:
                smile_detected = True

        if smile_detected:
            self.stress_score -= random.uniform(1.0, 3.0)
        else:
            self.stress_score += random.uniform(0.5, 2.0)

        self.stress_score = np.clip(self.stress_score, 0, 100)
        return round(self.stress_score, 2)

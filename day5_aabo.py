import cv2
import tkinter as tk
from PIL import Image, ImageTk
import pyttsx3
import time

# 🔊 Voice
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()

# 🧠 Responses
def lab():
    speak("The lab is in Block A, second floor")

def canteen():
    speak("Canteen is near the main gate")

def office():
    speak("Office is in Block B")

# 👁️ Face detection
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# 📱 Camera (mobile)
cap = cv2.VideoCapture("http://192.0.0.4:8080/video")

last_spoken = 0
cooldown = 6

# 🖥️ UI
root = tk.Tk()
root.title("AABO System")
root.attributes('-fullscreen', True)
root.configure(bg="black")

# Title
title = tk.Label(root, text="AABO Assistant", font=("Arial", 35),
                 fg="white", bg="black")
title.pack(pady=10)

# Camera display
camera_label = tk.Label(root)
camera_label.pack()

# Buttons
frame = tk.Frame(root, bg="black")
frame.pack(pady=20)

tk.Button(frame, text="Lab", font=("Arial", 18), width=15, command=lab).grid(row=0, column=0, padx=20)
tk.Button(frame, text="Canteen", font=("Arial", 18), width=15, command=canteen).grid(row=0, column=1, padx=20)
tk.Button(frame, text="Office", font=("Arial", 18), width=15, command=office).grid(row=0, column=2, padx=20)

# Exit
tk.Button(root, text="Exit", command=root.destroy).pack(pady=20)

# 🎥 Update camera
def update_frame():
    global last_spoken

    ret, frame = cap.read()
    if ret:
        frame = cv2.resize(frame, (640, 480))

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) > 0:
            current_time = time.time()
            if current_time - last_spoken > cooldown:
                speak("Welcome. I am Aabo. How can I help you?")
                last_spoken = current_time

            cv2.putText(frame, "AABO Active", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        else:
            cv2.putText(frame, "Waiting...", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

        # Convert to Tkinter image
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)
        imgtk = ImageTk.PhotoImage(image=img)

        camera_label.imgtk = imgtk
        camera_label.configure(image=imgtk)

    root.after(10, update_frame)

# Start
update_frame()
root.mainloop()

cap.release()
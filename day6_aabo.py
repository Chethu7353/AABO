import tkinter as tk
from PIL import Image, ImageTk
import pyttsx3
import threading
import time

# 🔊 Speak with animation
def speak(text):
    def run():
        engine = pyttsx3.init()
        engine.setProperty('rate', 120)

        # Start animation
        start_animation()

        engine.say(text)
        engine.runAndWait()

        # Stop animation
        stop_animation()

    threading.Thread(target=run).start()


# 🎭 Animation control
animating = False

def start_animation():
    global animating
    animating = True
    animate()

def stop_animation():
    global animating
    animating = False
    avatar_label.config(image=face_idle_img)

def animate():
    if not animating:
        return

    for frame in talk_frames:
        if not animating:
            break
        avatar_label.config(image=frame)
        root.update()
        time.sleep(0.15)  # speed of talking

    root.after(10, animate)

# 🧠 Responses
def lab():
    speak("The lab is in Block A, second floor")

def canteen():
    speak("Canteen is near the main gate")

def office():
    speak("Office is in Block B")

def welcome():
    speak("Welcome. I am Aabo. How can I help you?")

# 🖥️ UI
root = tk.Tk()
root.title("AABO Assistant")
root.attributes('-fullscreen', True)
root.configure(bg="black")

# 🖼️ Load images
idle = Image.open("face_idle.png").resize((300, 400))
talk1 = Image.open("face_talk1.png").resize((300, 400))
talk2 = Image.open("face_talk2.png").resize((300, 400))

face_idle_img = ImageTk.PhotoImage(idle)
talk_frames = [
    ImageTk.PhotoImage(talk1),
    ImageTk.PhotoImage(talk2)
]

# Avatar
avatar_label = tk.Label(root, image=face_idle_img, bg="black")
avatar_label.pack(pady=30)

# Title
tk.Label(root, text="AABO Assistant",
         font=("Arial", 35),
         fg="white", bg="black").pack(pady=20)

# Buttons
frame = tk.Frame(root, bg="black")
frame.pack(pady=30)

tk.Button(frame, text="Lab", font=("Arial", 18), width=15, command=lab).grid(row=0, column=0, padx=20)
tk.Button(frame, text="Canteen", font=("Arial", 18), width=15, command=canteen).grid(row=0, column=1, padx=20)
tk.Button(frame, text="Office", font=("Arial", 18), width=15, command=office).grid(row=0, column=2, padx=20)

# Exit
tk.Button(root, text="Exit", command=root.destroy).pack(pady=40)

# Welcome
root.after(1000, welcome)

root.mainloop()
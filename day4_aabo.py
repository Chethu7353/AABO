import tkinter as tk
import pyttsx3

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

def welcome():
    speak("Welcome. I am Aabo. How can I help you?")

# 🖥️ UI
root = tk.Tk()
root.title("AABO Assistant")
root.attributes('-fullscreen', True)

# Background
root.configure(bg="black")

# Title
label = tk.Label(root, text="AABO Assistant", font=("Arial", 40),
                 fg="white", bg="black")
label.pack(pady=40)

# Buttons
btn1 = tk.Button(root, text="Lab", font=("Arial", 20),
                 width=20, command=lab)
btn1.pack(pady=20)

btn2 = tk.Button(root, text="Canteen", font=("Arial", 20),
                 width=20, command=canteen)
btn2.pack(pady=20)

btn3 = tk.Button(root, text="Office", font=("Arial", 20),
                 width=20, command=office)
btn3.pack(pady=20)

# Exit button
exit_btn = tk.Button(root, text="Exit", font=("Arial", 15),
                     command=root.destroy)
exit_btn.pack(pady=40)

# Start with welcome
root.after(1000, welcome)

root.mainloop()
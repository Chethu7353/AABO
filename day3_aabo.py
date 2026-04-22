import cv2
import time
import speech_recognition as sr
import pyttsx3

# 🔊 SPEAK FUNCTION (FIXED)
def speak(text):
    print("AABO:", text)

    engine = pyttsx3.init()  # 🔥 re-init every time (fixes no-sound bug)
    engine.setProperty('rate', 150)

    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)

    engine.say(text)
    engine.runAndWait()


# 🎤 Speech recognition
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            text = recognizer.recognize_google(audio)
            print("You:", text)
            return text
        except:
            speak("Sorry, I did not catch that")
            return ""


# 🧠 Response system
def respond(user_input):
    text = user_input.lower()

    if "lab" in text:
        return "The lab is in Block A, second floor"

    elif "Parking" in text:
        return "Canteen is near the main gate"

    elif "office" in text:
        return "Office is in Block B"

    elif "hello" in text:
        return "Hello, how can I assist you"

    else:
        return "Sorry, I did not understand"


# 👁️ Face detection
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# 📱 Mobile camera (CHANGE IP if needed)
cap = cv2.VideoCapture("http://192.0.0.4:8080/video")

last_spoken_time = 0
cooldown = 8

# 🔊 Test voice at start
speak("Aabo system is starting")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera not working")
        break

    frame = cv2.resize(frame, (640, 480))  # smooth performance

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) > 0:
        cv2.putText(frame, "AABO Active", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        current_time = time.time()

        if current_time - last_spoken_time > cooldown:
            speak("Welcome. I am Aabo. How can I help you?")
            last_spoken_time = current_time

            # 🎤 Listen to user
            user_input = listen()

            if user_input:
                answer = respond(user_input)
                speak(answer)

    else:
        cv2.putText(frame, "Waiting...", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

    cv2.imshow("AABO Voice Assistant", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
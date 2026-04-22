import cv2
import pyttsx3
import time

# 🔊 Initialize voice engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# 👁️ Load face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# 📷 Open camera (0 = laptop cam)
cap = cv2.VideoCapture(0)

last_spoken_time = 0
cooldown = 5  # seconds delay between speaking

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera not working")
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) > 0:
        # Show text on screen
        cv2.putText(frame, "Person Detected", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        current_time = time.time()

        # Speak only after cooldown
        if current_time - last_spoken_time > cooldown:
            speak("Welcome to Aabo")
            last_spoken_time = current_time

    # Show camera window
    cv2.imshow("AABO - Day 1", frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
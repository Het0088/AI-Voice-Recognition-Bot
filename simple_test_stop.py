import pyttsx3
import speech_recognition as sr
import threading
import time

# Global variable to control speech
speech_active = True

# Initialize the text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Slower rate for testing

def listen_for_stop():
    """Listen for the 'stop' command"""
    global speech_active
    
    print("Listening for 'stop' command...")
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
        
    try:
        command = r.recognize_google(audio)
        print(f"Heard: {command}")
        if 'stop' in command.lower():
            speech_active = False
            print("Stop command detected!")
    except Exception as e:
        print(f"Error: {e}")

# Start the listening thread
stop_thread = threading.Thread(target=listen_for_stop)
stop_thread.daemon = True
stop_thread.start()

# Speak a long text
print("Speaking... Say 'stop' to interrupt")
text = "This is a test of the speech interruption feature. I will keep talking for a while. You can say stop at any time to interrupt me. Let's see if it works correctly."

# Split text into words and speak in chunks
words = text.split()
for i in range(0, len(words), 3):
    if not speech_active:
        print("Speech interrupted!")
        break
    
    chunk = " ".join(words[i:i+3])
    print(f"Speaking: {chunk}")
    engine.say(chunk)
    engine.runAndWait()
    time.sleep(0.5)  # Pause between chunks

print("Test completed") 
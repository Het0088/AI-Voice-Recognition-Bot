import pyttsx3
import speech_recognition as sr
import threading
import time

# Global variable to control speech
speech_active = True

# Initialize the text-to-speech engine
assistant = pyttsx3.init('sapi5')
assistant.setProperty('rate', 190)

def listen_for_stop():
    """Listen for the 'stop' command in the background"""
    global speech_active
    
    print("Listening for 'stop' command...")
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        r.energy_threshold = 400  # Adjust based on your environment
        audio = r.listen(source, phrase_time_limit=2)  # Short time limit for quick response
        
        try:
            command = r.recognize_google(audio, language='en-in')
            print(f"Heard: {command}")
            if 'stop' in command.lower():
                speech_active = False
                print("Speech stopped by user command")
        except Exception as e:
            print(f"Error in listening: {e}")

def speak(audio):
    global speech_active
    speech_active = True
    
    print(f"Speaking: {audio}")
    
    # Start a background thread to listen for "stop" command
    stop_listener = threading.Thread(target=listen_for_stop)
    stop_listener.daemon = True
    stop_listener.start()
    
    # Break the text into smaller chunks for better interruption handling
    words = audio.split()
    chunk_size = 5  # Number of words per chunk
    chunks = [' '.join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]
    
    for chunk in chunks:
        if not speech_active:
            assistant.stop()  # Stop current speech
            print("Speech interrupted!")
            break
        
        print(f"Chunk: {chunk}")
        assistant.say(chunk)
        assistant.runAndWait()
        
        # Small pause between chunks to check for stop command
        time.sleep(0.1)
    
    # Reset speech_active for next speech
    speech_active = True

# Test with a long text
test_text = "This is a very long text that will be spoken by the assistant. While it is speaking, you can say stop to interrupt the speech. This will demonstrate how the stop functionality works in the JARVIS assistant. The text will continue for a while to give you time to say stop. Let's see if it works correctly."

print("Starting speech test. Say 'stop' to interrupt.")
speak(test_text)
print("Test completed.") 
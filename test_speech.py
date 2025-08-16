import speech_recognition as sr

# Create a recognizer instance
recognizer = sr.Recognizer()

# Print the available methods in the recognizer object
print("Available methods in recognizer:")
print([method for method in dir(recognizer) if not method.startswith('_')])

# Check if recognize_google is available
if 'recognize_google' in dir(recognizer):
    print("recognize_google method is available")
else:
    print("recognize_google method is NOT available")

# Print the version of SpeechRecognition
print(f"SpeechRecognition version: {sr.__version__}")

# Try to use the microphone (optional test)
try:
    with sr.Microphone() as source:
        print("Microphone is working")
except Exception as e:
    print(f"Microphone error: {e}") 
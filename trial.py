import speech_recognition as sr

def list_microphones():
    # List all available microphone devices
    mic_list = sr.Microphone.list_microphone_names()
    print("Available microphones:")
    for index, mic_name in enumerate(mic_list):
        print(f"{index}: {mic_name}")

def check_microphone(mic_index=None):
    recognizer = sr.Recognizer()

    # If mic_index is provided, use it; otherwise, use the default microphone
    mic = sr.Microphone(device_index=mic_index) if mic_index is not None else sr.Microphone()

    with mic as source:
        print("Adjusting for ambient noise... Please wait.")
        recognizer.adjust_for_ambient_noise(source, duration=5)
        print("Microphone is ready. Say something!")
        
        try:
            audio = recognizer.listen(source, timeout=10)  # Listen for up to 10 seconds
            print("Audio captured, trying to recognize...")
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
        except sr.WaitTimeoutError:
            print("Listening timed out while waiting for phrase to start.")
        except Exception as e:
            print(f"An error occurred: {e}")

# List available microphones
list_microphones()

# Check the microphone (specify the index of your microphone if needed)
mic_index = None  # Change this to the index of your microphone if necessary
check_microphone(mic_index)

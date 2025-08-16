import pyttsx3
import speech_recognition as sr
import webbrowser
import wikipedia
import pyaudio
from googletrans import Translator  
import PyPDF2
from bs4 import BeautifulSoup
import pywhatkit
from pywikihow import search_wikihow
from tkinter import Tk
from gtts import gTTS
from tkinter import StringVar
from pytube import YouTube
from tkinter import Label
from tkinter import Entry
from tkinter import Button
import os
import requests
import datetime
import keyboard
import pyautogui
import threading
import time
from basic_brain import JarvisBrain  # Import the JarvisBrain class from basic_brain
import automation
# Initialize the brain
jarvis_brain = JarvisBrain()

# Global variable to control speech
speech_active = True

Assistant = pyttsx3.init('sapi5')

voices = Assistant.getProperty('voices')

Assistant.setProperty('voices', voices[0].id)

Assistant.setProperty('rate',190)

def listen_for_stop():
    """Listen for the 'stop' command in the background"""
    global speech_active
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)  # Adjust for ambient noise
        r.energy_threshold = 400  # Adjust based on your environment
        try:
            audio = r.listen(source, phrase_time_limit=3)  # Short time limit for quick response
            
            try:
                command = r.recognize_google(audio, language='en-in')
                print(f"Heard while speaking: {command}")
                if 'stop' in command.lower() or 'ruk' in command.lower() or 'રોકો' in command.lower():
                    speech_active = False
                    print("Speech stopped by user command")
            except:
                pass  # Ignore errors in background listening
        except:
            pass  # Ignore listening errors

def Say(audio):
    global speech_active
    speech_active = True
    
    print("    ")
    print(f": {audio}")
    print("    ")
    
    # Start a background thread to listen for "stop" command
    stop_listener = threading.Thread(target=listen_for_stop)
    stop_listener.daemon = True
    stop_listener.start()
    
    # Break the text into larger chunks for smoother speech
    words = audio.split()
    chunk_size = 15  # Increased from 5 to 15 words per chunk
    chunks = [' '.join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]
    
    for chunk in chunks:
        if not speech_active:
            try:
                Assistant.stop()  # Stop current speech
            except:
                pass  # Ignore errors if stop fails
            break
        
        Assistant.say(chunk)
        Assistant.runAndWait()
        
        # Reduced pause between chunks to make speech more continuous
        time.sleep(0.05)  # Reduced from 0.1 to 0.05
    
    # Reset speech_active for next speech
    speech_active = True

def Listening():
    
    Command = sr.Recognizer()
    
    with sr.Microphone() as source:
        
        print("Listening...")
        
        Command.pause_threshold = 1
        
        audio = Command.listen(source)


        try:
            print("Recognising...")
            
            query = Command.recognize_google(audio,language='en-in')
            
            print(f"You said : {query}")

        except Exception as Error:
            
            print(Error)
            
            return "none"

        return query.lower()
    
def TaskExe():
    
    Say("Hello! how may I help you?")
    
    def wishMe():
        hour = int(datetime.datetime.now().hour)
        
        if hour>=5 and hour<12:
            
            Say("Good Morning Judges!")
            
            Say("Welcome to our project JARVIS.")

        elif hour>=12 and hour<18:
            
            Say("Good Afternoon Judges!")
            
            Say("I am Jarvis. How may i help you")

        else:

            Say("Good Evening Judges!")
            
            Say("I am Jarvis sir. How may i help you")

    def Music():
        
        Say("which song do you want to listen, tell me the name of the song.")
        
        musicName = Listening()

        if 'beat 9 ' in musicName:
            
            os.startfile('F:\\Users\\hetpa\\Music\\beat 9.mp3')

        else:

            pywhatkit.playonyt(musicName)
            
            Say("your song has started playing!, Enjoy sir.")

    def Temp():
        """Get temperature data using a more reliable method"""
        try:
            search = "temperature in " + Listening()
            url = f"https://www.google.com/search?q={search}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
            }
            
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, "html.parser")
            
            # Try different possible class names since Google changes them
            possible_classes = ["BNeawe iBp4i AP7Wnd", "BNeawe tAd8D AP7Wnd", "BNeawe"]
            
            temperature = None
            for class_name in possible_classes:
                temp_element = soup.find("div", class_=class_name)
                if temp_element and '°' in temp_element.text:
                    temperature = temp_element.text
                    break
            
            # If still not found, try a different approach
            if not temperature:
                # Look for any text containing both digits and the degree symbol
                for element in soup.find_all(['div', 'span']):
                    if element.text and '°' in element.text and any(c.isdigit() for c in element.text):
                        temperature = element.text.strip()
                        break
            
            if temperature:
                Say(f"The current {search} is {temperature}")
            else:
                Say(f"I'm sorry, I couldn't fetch the temperature data. The weather service might be unavailable.")
            
        except Exception as e:
            print(f"Error in Temp function: {str(e)}")
            Say("Sorry, I encountered an error while fetching the temperature. Please try again later.")

    def YoutubeAuto():
        
        Say("Whats Your Command ?")
        
        comm = Listening()

        if 'pause' in comm:
            
            keyboard.press('space bar')

        elif 'restart' in comm:
            
            keyboard.press('0')
            
        elif 'play' in comm:
            
            keyboard.press('space bar')

        elif 'mute' in comm:
            
            keyboard.press('m')

        elif 'skip' in comm:
            
            keyboard.press('l')

        elif 'back' in comm: 
            
            keyboard.press('j')

        elif 'full screen' in comm:
            
            keyboard.press('f')

        elif 'film mode' in comm:
            
            keyboard.press('t')
            
        elif 'theatre mode' in comm:
            
            keyboard.press('t')

        Say("Done Sir")

    def ChromeAuto():
        
        Say("Chrome Automation started!")

        command = Listening()

        if 'close this tab' in command:
            
            keyboard.press_and_release('ctrl + w')
            
        elif 'close tab' in command:
            
            keyboard.press_and_release('ctrl + w')

        elif 'open new tab' in command:
            
            keyboard.press_and_release('ctrl + t')

        elif 'open new window' in command:
            
            keyboard.press_and_release('ctrl + n')

        elif 'history' in command:
            
            keyboard.press_and_release('ctrl +h')
            
        elif 'refresh' in query:
            
            keyboard.press_and_release('F5')

        elif 'incongnito tab' in command:
                
            keyboard.press_and_release('ctrl + shift + n')

    def Reader():
        Say("Tell Me The Name Of The Book!")

        name = Listening()

        if 'science chapter 10' in name:

            os.startfile('D:\\jarvis\\Science ch-10.pdf')
            
            book = open('D:\\jarvis\\Science ch-10.pdf','rb')
            
            pdfreader = PyPDF2.PdfFileReader(book)
            
            pages = pdfreader.getNumPages()
            
            Say(f"Number Of Pages In This Books Are {pages}")
            
            Say("From Which Page I Have To Start Reading ?")
            
            numPage = int(input("Enter The Page Number :"))
            
            page = pdfreader.getPage(numPage)
            
            text = page.extractText()
            
            Say("In Which Language I Have To Read ?")
            
            lang = Listening()

            if 'hindi' in lang:
                
                transl = Translator()
                
                textHin = transl.translate(text,'hi')
                
                textm = textHin.text
                
                speech = gTTS(text = textm )
                
                try:
                    speech.save('book.mp3')
                    
                    pyaudio('book.mp3')
                    
                except:
                    pyaudio('book.mp3')
            else:
                Say(text)

        elif 'science chapter 13' in name:
            
            os.startfile('D:\\jarvis\\Science ch-13.pdf')
            
            book = open('D:\\jarvis\\Science ch-13.pdf','rb')
            
            pdfreader = PyPDF2.PdfFileReader(book)
            
            pages = pdfreader.getNumPages()
            
            Say(f"Number Of Pages In This Books Are {pages}")
            
            Say("From Which Page I Have To Start Reading ?")   
            
            numPage = int(input())
            
            page = pdfreader.getPage(numPage)
            
            text = page.extractText()
            
            Say("In Which Language I Have To Read ?")
            
            lang = Listening()


        elif 'SS chapter 10' in name:
            
            os.startfile('D:\\jarvis\\ss chapter 10.pdf')
            
            book = open('D:\\jarvis\\ss chapter 10.pdf','rb')
            
            pdfreader = PyPDF2.PdfFileReader(book)
            
            pages = pdfreader.getNumPages()
            
            Say(f"Number Of Pages In This Books Are {pages}")           
            
            Say("From Which Page I Have To Start Reading ?")
            
            numPage = int(input())
            
            page = pdfreader.getPage(numPage)
            
            text = page.extractText()
            
            Say("In Which Language I Have To Read ?")
            
            lang = Listening()

            if 'hindi' in lang:
                
                transl = Translator()
                
                textHin = transl.translate(text,'hi')
                
                textm = textHin.text
                
                speech = gTTS(text = textm )
                
                try:

                    speech.save('book.mp3')
                    pyaudio('book.mp3')

                except:
                    pyaudio('book.mp3')

            else:
                Say(text)
                
    while True:
        query = Listening()
        
        if 'hello' in query:
            
            Say("Hello sir, i am jarvis your personal AI assistant.")
            
            Say("how may i help you?")

        elif 'how are you' in query:
            
            Say("I'm fit and fine, what about you?")
            
        elif 'yes' in query:
            
            Say("You need a good reason for the")

        elif 'a break' in query:
            
            Say("Ok sir, call me anytime by just saying wakeup jarvis")
            
            break
        
        elif 'greet' in query:
            
            wishMe()

        elif 'my school location' in query:
            
            Say("Ok Sir , Wait A Second!")
            
            webbrowser.open('https://www.google.com/maps/@22.3366603,73.2173052,81m/data=!3m1!1e3')
            
        elif 'whatsapp message' in query:
            
            name = query.replace("whatsapp message","")

            name = name.replace("can","")

            name = name.replace("a","")

            name = name.replace("to","")

            name = name.replace("jarvis","")

            name = name.replace("send","")

            name = name.replace("you","")

            name = name.replace("","")

            name = name.replace("hey","")

            name = name.replace("please","")

            name = name.replace("message","")

            Name = str(name)

            Say(f"What's the message for{Name}.")

            mesg = Listening()

            from automation import whatsapp
            
            whatsapp(Name,mesg)
            
        elif 'telegram message' in query:                     
            
            name = query.replace("telegram message","")
            
            name = name.replace("can","")
            
            name = name.replace("a","")
            
            name = name.replace("to","")
            
            name = name.replace("jarvis","")
            
            name = name.replace("send","")
            
            name = name.replace("hey","")
            
            name = name.replace("please","")
            
            name = name.replace("message","")
            
            Name = str(name)
            
            Say(f"What's the message for{Name}.")
            
            meage = Listening()
            
            from automation import telegram
            
            telegram(Name,meage)
                      
        elif 'video call' in query:
                
            name = query.replace("video call","")
            
            name = name.replace("can","")
            
            name = name.replace("you","")
            
            name = name.replace("make","")
            
            name = name.replace("a","")
            
            name = name.replace("call","")
            
            name = name.replace("to","")
            
            from automation import whatsappvideocall
            
            
            Name = str(name)
            
            Say(f"Video Calling {Name}.")        
            
            whatsappvideocall(Name)    
                             
        elif 'whatsapp call' in query:
                
                
                
            name = query.replace("whatsapp call","")
            
            name = name.replace("can","")
            
            name = name.replace("a","")
            
            name = name.replace("to","")

            name = name.replace("jarvis","")
            
            name = name.replace("do","")
            
            name = name.replace("hey","")
            
            name = name.replace("make","")
            
            name = name.replace("call whatsapp","")
            
            name = name.replace("call","")
            
            name = name.replace("please","")

            Name = str(name)
            
            Say(f"Making a call to{Name}.")        
            
            from automation import whtsappcall
            
            whtsappcall(Name)
                        
        elif 'telegram call' in query:
                
            name = query.replace("telegram call","")
            
            name = name.replace("can","")
            
            name = name.replace("a","")
            
            name = name.replace("to","")
            
            name = name.replace("jarvis","")
            
            name = name.replace("do","")
            
            name = name.replace("hey","")
            
            name = name.replace("make","")
            
            name = name.replace("call telegram","")
            
            name = name.replace("call","")
            
            name = name.replace("please","")
            
            nam = str(name)
            
            Say(f"Making a call to{Name}.")     
               
            from automation import telegramcall
            
            telegramcall(nam)
            
        elif 'email' in query:
            
            bol = query.replace("send an email","")    
            
            bol = bol.replace("to","")
            
            bol = bol.replace("at the rate","@")
            
            bol = bol.replace("underscore","_")
            
            bol = bol.replace("point",".")
            
            bol = bol.replace("dot",".")

            bol = bol.replace("dollar","$")

            bol = bol.replace("hyphen","-")

            bol = bol.replace("minus","-")
            
            bol = bol.replace(" ","")
            
            bol = bol.replace("sony","soni")

            Bolo = str(bol)
            
            Say(f"Wait a minute to send email to {Bolo}")
            
            from automation import mail
            
            Say("What's the subject?")
            
            Subject = Listening()
            
            Say("What's the Data?")
            
            Data = Listening()
            
            mail(Bolo,Subject,Data)
                      
        elif 'instagram message' in query:
            
            name = query.replace("instagram message","")
            
            name = name.replace("can","")
            
            name = name.replace("a","")
            
            name = name.replace("hcker","hacker")
            
            name = name.replace("","")
            
            
            name = name.replace("to","")
            
            name = name.replace("jarvis","")
            
            name = name.replace("n","")
            
            
            name = name.replace("send","")
             
            name = name.replace("hey","")
            
            
            name = name.replace("please","")
            
            name = name.replace("message","")
            
            kaam = str(name)
            
            Say(f"What's the message for {kaam}.")
            
            chat = Listening()
            
            from automation import instagrammsg
            
            instagrammsg(kaam,chat)
                      
        elif 'instagram call' in query:
            
            name = query.replace("instagram call","")
            
            name = name.replace("can","")
            
            name = name.replace("a","")
            
            name = name.replace("hcker","hacker")
            
            name = name.replace("","")
            
            
            name = name.replace("to","")
            
            name = name.replace("jarvis","")
            
            name = name.replace("send","")
            
            name = name.replace("hey","")
            
            name = name.replace("please","")
            
            name = name.replace("message","")
            
            naam = str(name)
            
            from automation import instagramcall
            instagramcall(naam)           
            
        elif 'spotify' in query:
            
            Say("Wait a minute!...")
            
            ham = query.replace("spotify","")
            
            ham = ham.replace("play","")
            
            
            
            ham = ham.replace("the","")
            
            ham = ham.replace("song","")
            
            ham = ham.replace("of","")
            
            
            ham = ham.replace("on","")
            
            ham = ham.replace("can","")
            
            
            ham = ham.replace("you","")
            
            ham = ham.replace("please","")
            
            ham = ham.replace("hey","")
            
            ham = ham.replace("jarvis","")
            hame = str(ham)
            
            from automation import spotify
            
            spotify(hame)
                 
        elif 'on spotify' in query:
            
            Say("Wait a second...")
            
            Gam = query.replace("on","")  
            
            Gam = Gam.replace("spotify","")
            
            Gam = Gam.replace("search","")
            
            Gam = Gam.replace("for","")
            
            
            Gam = Gam.replace("can","")
            
            Gam = Gam.replace("you","")
            
            
            Gam = Gam.replace("please","")
            
            Gam = Gam.replace("hey","")
            
            Gam = Gam.replace("jarvis","")
            
            Game = str(Gam)
            
            from automation import spotifysearch
            
            spotifysearch()
            
            Say("Here's what you asked for!")
                          
        elif 'next' in query:
            
            Say("doin' it now")
            
            from automation import spitifynext
            
            spitifynext()
            
            Say("Done!")
            
        elif 'previos' in query:
            
            Say("Let me process it!")
            
            from automation import sotifyprevios
            
            sotifyprevios()
            
            Say("Done!")
            
        elif 'pause' in query:
            
            Say("Wait!")
            
            from automation import spotifypause
            
            spotifypause()
            
            Say("Done!")
                                      
        elif 'repeat me' in query:
            
            Say("Speak Sir!")
            
            jj = Listening()
            
            Say(f"You Said : {jj}")
            
        elif 'video downloader' in query:
            
            root = Tk()
            
            root.geometry('500x300')
            
            root.resizable(0,0)
            
            root.title("Youtube Video Downloader")
            
            Say("Enter Video Url Here !")
                        
            Label(root,text = "Youtube Video Downloader",font = 'arial 15 bold').pack()
            
            link = StringVar()
            
            Label(root,text = "Paste Yt Video URL Here",font = 'arial 15 bold').place(x=160,y=60)
            
            Entry(root,width = 70,textvariable = link).place(x=32,y=90)
            

            def VideoDownloader():
                url = YouTube(str(link.get()))
                
                video = url.streams.first()
                
                video.download()
                
                Label(root,text = "Downloaded",font = 'arial 15').place(x= 180,y=210)

            Button(root,text = "Download",font = 'arial 15 bold',bg = 'pale violet red',padx = 2 , command = VideoDownloader).place(x=180,y=150)

            root.mainloop()
            
            Say("Video Downloaded")

        elif 'alarm' in query:
            
            Say("Enter The Time !")
            
            time = input(": Enter The Time :")
            

            while True:
                Time_Ac = datetime.datetime.now()
                
                now = Time_Ac.strftime("%H:%M:%S")

                if now == time:
                    
                    Say("Time To Wake Up Sir!")
                    
                    pyaudio('Clock Alarm.mp3')
                    
                    Say("Alarm Closed!")

                elif now>time:
                    break

        elif 'remember that' in query:
            
            remeberMsg = query.replace("remember that","")
            
            remeberMsg = remeberMsg.replace("jarvis","")
            
            Say("You Tell Me To Remind You That :"+remeberMsg)
            
            remeber = open('data.txt','w')
            
            remeber.write(remeberMsg)
            
            remeber.close()

        elif 'what do you remember' in query:
            
            remeber = open('data.txt','r')
            
            Say("You Tell Me That" + remeber.read())

        elif 'how to' in query:
            
            Say("Getting Data From The Internet !")
            
            op = query.replace("jarvis","")
            
            max_result = 1
            
            how_to_func = search_wikihow(op,max_result)
            
            assert len(how_to_func) == 1
            
            how_to_func[0].print()
            
            Say(how_to_func[0].summary)

        elif 'launch' in query:
            
            Say("Tell Me The Name Of The Website!")
            
            name = Listening()
            
            web = 'https://www.' + name + '.com'
            
            webbrowser.open(web)
            
            Say("Done Sir!")
       
        elif 'on youtube' in query:    
                    
            Say("There we go!")
            
            query = query.replace("jarvis", "")
            
            query = query.replace("youtube", "")
            
            query = query.replace("on", "")
            
            query = query.replace("play", "")
            
            query = query.replace("hey", "")
            
            query = query.replace("ok", "")
            
            query = query.replace("search", "")
            
            query = query.replace("about", "")
            
            query = query.replace("for", "")
            
            web = 'https://www.youtube.com/results?search_query=' + query
            
            webbrowser.open(web)
            
            Say("Request finished!")
            
        elif 'on google' in query:
            
            Say("There we go!")
            
            query = query.replace("jarvis", "")
            
            query = query.replace("google", "")
            
            query = query.replace("on", "")            
            
            query = query.replace("search", "")
            
            query = query.replace("hey", "")
            
            query = query.replace("ok", "")
            
            query = query.replace("what", "")
            
            query = query.replace("about", "")
            
            query = query.replace("for", "")
            
            web = 'https://www.google.com/search?q=' + query
            
            pywhatkit.search(query)
            
            Say("Here is what you asked for!")
            
        elif 'meaning' in query:
            
            Say("There we go!")
            
            query = query.replace("jarvis", "")
                        
            query = query.replace("google", "")
            
            query = query.replace("on", "")

            query = query.replace("the", "")

            query = query.replace("web", "")
            
            query = query.replace("is", "")

            query = query.replace("meaning", "")

            query = query.replace("of", "")
            
            query = query.replace("search", "")            
            
            query = query.replace("hey", "")
            
            query = query.replace("ok", "")
            
            query = query.replace("what", "")
            
            query = query.replace("about", "")
            
            query = query.replace("for", "")
            
            web = 'https://www.google.com/search?q=' + query
            
            pywhatkit.search(query)
            
            Say("Here is what you asked for!")
         
        elif 'website' in query:
            
            Say("Ok sir, launching your request")
            
            query = query.replace("jarvis", "")
            
            query = query.replace("website", "")
            
            query = query.replace("webpage", "")
            
            query = query.replace("open", "")
            
            query = query.replace("hey", "")
            
            query = query.replace("ok", "")
            
            query = query.replace("of", "")
            
            query = query.replace(" ", "")
            
            web1 = query.replace("the", "")
            
            web2 = 'https://www.' + web1 + '.com'
            
            webbrowser.open(web2)
            
            Say("request accepted")
                
        elif 'open youtube' in query:
            
            Say("opening youtube!")
            
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            
            webbrowser.open("google.com")

        elif 'open instagram' in query:
            
            webbrowser.open("instagram.com")

        elif 'chess online' in query:
            
            webbrowser.open("Chess.com")

        elif 'open instagram' in query:
            
            Say("opening Instagram!")
            
            webbrowser.open("instagram.com")
            
        elif 'nasa hubblehub' in query:
            
            Say("Here is what you asked for!")
            
            webbrowser.open("hubblehub.org")

        elif 'krunker' in query:
            
            Say("opening the game...")
            
            webbrowser.open("krunker.io")

        elif 'prime music' in query:
            
            Say("opening Prime music!")
            
            webbrowser.open("music.amazon.in")
            
        elif 'on snapchat' in query or 'send snapchat' in query or 'snapchat message' in query or 'snapchat to' in query:
            query = query.replace("snapchat", "")
            query = query.replace("to", "")
            query = query.replace("message", "")
            query = query.replace("send", "")
            query = query.replace("a", "")
            query = query.replace("chat", "")
            query = query.replace("reply", "")
            query = query.replace("for", "")
            query = query.replace("on", "")
            nim=query
            Say(f"What's the Message for {nim}: ")
            msg=Listening()
            from automation import snapchat
            snapchat(nim,msg)

        elif 'the time' in query:
            
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            
            Say(f"Sir, The time is {strTime}\n")


        elif 'what can you do' in query:
            
            Say("i can do anything as i am an AI and for example, tell you time, play songs, open websites and much more...")
            
        elif 'about yourself' in query:
            
            Say("I am Jarvis. I am an artificial intelligence. I was created in python language and designed in Microsoft Visual Studio Code.")

        elif 'open code' in query:
            
            Say("opening vs code")
            
            codePath = "E:\\ETC\\Microsoft VS Code\\Code.exe"
            
            os.startfile(codePath)
    
        elif 'music' in query:
            
            Music()        

        elif 'your specifications' in query:
            
            Say("i have the speed of processing 4.8 TB per second, core i9 processor, 64 gb of RAM, and supersonic speed of processing.")

        elif 'good job' in query:
            
            Say("it was my pleasure!")
            
        elif 'greet the judges' in query:
            
            Say("hello! judges, i am jarvis an AI assistant")

        elif 'good night' in query:
            
            Say("Have a very tasty dream, dont forgot to tell me your dream the next day!")

        elif 'a joke' in query:
            
            Say("see your face in mirror, a better joke than never")

        elif 'gta V' in query:
            
            codePath = "C:\\Users\\hetpa\\OneDrive\\Desktop\\Grand Theft Auto V [7L].lnk"
            
            os.startfile(codePath)

        elif 'watch movie' in query:
            
            Say("let me show you the latest movies on prime video")
            
            webbrowser.open("primevideo.com")
            
        elif 'latest movies' in query:
            
            Say("let me show you the latest movies on prime video")
            
            webbrowser.open("primevideo.com")
            
        elif 'am bored' in query:
            
            Say("let me show you the latest movies on prime video")
            
            webbrowser.open("primevideo.com")

        elif 'favourite browser' in query:
            
            Say("here it is!")
            
            codePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            
            os.startfile(codePath)

        elif 'open chrome' in query:
            
            Say("here it is!")
            
            codePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            
            os.startfile(codePath)
             
        elif 'wikipedia' in query:
            
            Say("Searching on wikipedia...")
            
            query = query.replace("Jarvis", "")
            
            query = query.replace("on", "")
            
            query = query.replace("wikipedia", "")
            
            query = query.replace("hey", "")
            
            query = query.replace("ok", "")
            
            query = query.replace("Tell me about", "")
            
            query = query.replace("about", "")
            
            query = query.replace("for", "")

            query = query.replace("now", "")

            query = query.replace("me", "")

            query = query.replace("tell", "")

            query = query.replace("about", "")
            
            wiki = wikipedia.summary(query,2)
            
            Say(f"according to my source : {wiki}")
           
        elif 'space news' in query:
            
            Say("Tell me the date for the news extraction process...")
             
            Date = Listening() 
            
            from Features import DateConverter
            
            value = DateConverter(Date)
            
            from Nasa import NasaNews
            
            NasaNews(value)           
                        
        elif 'track is' in query:
    
            from Nasa import IssTracker

            IssTracker()
            
        elif 'near earth' in query:
            from Nasa import Astro
            from Features import DateConverter
            Say("Tell Me The Starting Date .")
            start = Listening()
            start_date = DateConverter(Listening)
            Say("And Tell Me The End Date .")
            end = Listening()
            end_date = DateConverter(end)
            Astro(start_date,end_date=end_date)
            
        elif 'screenshot' in query:
            kk = pyautogui.screenshot()
            kk.save('D:\\')
            
        elif 'greet' in query:
            wishMe()
                    
        elif 'mars images' in query:
            from Nasa import MarsImage
            MarsImage()
            
        elif 'mass images' in query:
            from Nasa import MarsImage
            MarsImage()            

        elif 'wish me' in query:
            wishMe()     
           
        elif 'temperature' in query:
            Temp()
            
        elif 'automate youtube' in query:
            YoutubeAuto() 
               
        elif 'automate chrome' in query:
            ChromeAuto()
            
        elif 'read a book' in query:
            Reader()
            
        elif 'test stop feature' in query or 'test speech stopping' in query or 'demonstrate stop feature' in query:
            TestStopFeature()
            
        elif 'ask brain' in query or 'use brain' in query or 'think about' in query:
            # Extract the actual question from the query
            if 'ask brain' in query:
                brain_query = query.replace('ask brain', '').strip()
            elif 'use brain' in query:
                brain_query = query.replace('use brain', '').strip()
            elif 'think about' in query:
                brain_query = query.replace('think about', '').strip()
            
            if brain_query:
                Say("Let me think about that...")
                response = jarvis_brain.think(brain_query)
                Say(response)
            else:
                Say("What would you like me to think about?")
                brain_query = Listening()
                if brain_query != "none":
                    Say("Thinking...")
                    response = jarvis_brain.think(brain_query)
                    Say(response)
        
        elif 'teach you' in query or 'learn this' in query or 'remember this' in query:
            Say("I'm ready to learn. What topic should I learn about?")
            tag = Listening()
            
            if tag != "none":
                Say(f"Please provide some examples of how someone might ask about {tag}")
                patterns_text = Listening()
                
                if patterns_text != "none":
                    patterns = [pattern.strip() for pattern in patterns_text.split('and')]
                    
                    Say(f"How should I respond to questions about {tag}?")
                    responses_text = Listening()
                    
                    if responses_text != "none":
                        responses = [response.strip() for response in responses_text.split('and')]
                        
                        Say("Learning this new information...")
                        result = jarvis_brain.add_training_data(tag, patterns, responses)
                        Say(result)
                        Say("I've learned something new! You can test me by asking about it.")
                    else:
                        Say("I couldn't understand the responses. Let's try again later.")
                else:
                    Say("I couldn't understand the patterns. Let's try again later.")
            else:
                Say("I couldn't understand the topic. Let's try again later.")
        
        elif 'recent conversations' in query or 'conversation history' in query or 'what did we talk about' in query:
            Say("Here are our recent conversations:")
            recent_conversations = jarvis_brain.get_recent_conversations()
            Say(recent_conversations)
        
        # If no specific command is recognized, use the brain for general conversation
        elif query != "none" and len(query) > 5 and not any(keyword in query for keyword in ['jarvis', 'hey', 'hello', 'hi']):
            # This is likely a conversational query, use the brain
            response = jarvis_brain.think(query)
            Say(response)

# Add training data programmatically
jarvis_brain.add_training_data(
    tag="cricket_info",
    patterns=["what is cricket", "how do you play cricket", "tell me about cricket"],
    responses=["Cricket is a bat-and-ball game played between two teams of eleven players."]
)

TaskExe()

def TestStopFeature():
    """Demonstrate the speech stopping feature"""
    Say("I will now demonstrate the speech stopping feature. I will speak for a while, and you can say 'stop' at any time to interrupt me. This is useful when you want me to stop talking in the middle of a long response. Let me continue speaking for a while so you have time to test this feature. You can say stop in English, or 'ruk' in Hindi, or 'રોકો' in Gujarati. Let's see if it works correctly.")
    Say("Did you try the stop feature? If it worked, you were able to stop me from speaking. If not, you can try again later.")
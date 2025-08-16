from os import startfile
from pyautogui import click
from keyboard import press
from keyboard import write
from time import sleep
import webbrowser
def whatsapp(name,msg):
    
    click(x=721, y=1053)
    
    sleep(2)

    write('Whatsapp')

    press('enter')
    
    click(x=206, y=194)
    
    sleep(1)
   
    write(name)
    
    sleep(1)
    
    click(x=233, y=416)
    
    sleep(0.5)
    
    click(x=1359, y=1024)
    
    write(msg)
    
    press('enter')
    
def whtsappcall(name):
    
    click(x=721, y=1053)
    
    sleep(2)

    write('Whatsapp')

    sleep(1)

    press('enter')
    
    click(x=206, y=194)
    
    sleep(1)

    write(name)
    
    sleep(1)
    
    click(x=233, y=416)
    
    sleep(1)
    
    click(x=1758, y=100)    

def whatsappvideocall(name):
    
    click(x=721, y=1053)
    
    sleep(2)

    write('Whatsapp')

    sleep(1)

    press('enter')

    click(x=206, y=194)
    
    sleep(1)

    write(name)
    
    sleep(1)
    
    click(x=233, y=416)
    
    sleep(1)
    
    click(x=1670, y=90)
    
def mail(to,subject,data):
    
    startfile("C:\Users\Asus\AppData\Local\Programs\Opera GX\launcher.exe")
    
    sleep(8)
    
    click(x=201, y=137)
    
    sleep(10)
    
    click(x=187, y=323)
    
    sleep(1)
    
    click(x=1214, y=482)
    
    sleep(1)
    
    write(to)
    
    sleep(1)
    
    click(x=1169, y=595)
    
    sleep(1)
    
    click(x=1169, y=595)
    
    write(subject)
    
    sleep(1)
    
    click(x=1564, y=808)
    
    write(data)
    
    click(x=1120, y=1034)
    
def telegram(name,meage):
        
    click(x=721, y=1053)
    
    sleep(2)

    write('Telegram')

    sleep(1)

    press('enter')
    
    sleep(3)
    
    click(x=314, y=68)
    
    write(name)
    
    sleep(1)
    
    click(x=179, y=160)
    
    sleep(1)
    
    click(x=1064, y=1048)
    
    sleep(1)
    
    write(meage)
    
    sleep(1)
    
    press('enter')
    
def telegramcall(nam):

    click(x=721, y=1053)
    
    sleep(2)

    write('Telegram')

    sleep(1)

    press('enter')
    
    sleep(3)
    
    click(x=314, y=68)
    
    sleep(1)
    
    write(nam)
    
    sleep(1)
    
    click(x=179, y=160)
    
    sleep(1)
    
    click(x=1896, y=73)
    
def instagrammsg(naam,chat):
    startfile("C:\\Users\\BRIGHT SCHOOL\\AppData\\Local\\Programs\\Opera GX\\launcher.exe")
    
    sleep(3)

    click(x=497, y=86)
    
    sleep(1)
    
    write("www.instagram.com") # Webpage open
    
    sleep(3)
    
    press('enter') # Opened Insta
    
    sleep(2)
    
    click(x=128, y=477)
    
    sleep(3)
    
    click(x=616, y=364)
    
    sleep(3)
    
    write(naam)
    
    sleep(3)
    
    press('enter')
    
    sleep(3)
    
    click(x=419, y=511)
    
    sleep(3)
    
    click(x=1598, y=269)
    
    sleep(2)
    
    click(x=1165, y=968)
    
    sleep(3)
    
    write(chat)
    
    sleep(2)
    
    press('enter')
    
def instagramcall(naam):
    startfile("C:\\Users\\BRIGHT SCHOOL\\AppData\\Local\\Programs\\Opera GX\\launcher.exe")
    
    sleep(3)

    click(x=497, y=86)
    
    sleep(2)
    
    write("www.instagram.com") # Webpage open
    
    sleep(4)
    
    press('enter') # Opened Insta
    
    sleep(5)
    
    click(x=128, y=477)
    
    sleep(4)
    
    click(x=616, y=364)
    
    sleep(4)
    
    write(naam)
    
    sleep(2)
    
    press('enter')
    
    sleep(2)
    
    click(x=419, y=511)
    
    sleep(2)
    
    click(x=1598, y=269)
    
    sleep(3)
    
    click(x=1747, y=270)
    
    sleep(3)
    
    click(x=1682, y=763)
    
def spotify(song):
    
    click(x=721, y=1053)
    
    sleep(2)

    write('Spotify')

    sleep(1)

    press('enter')
    
    sleep(10)
    
    click(x=136, y=179)
    
    sleep(1)
    
    click(x=1097, y=59)
    
    sleep(1)
    
    write(song)
    
    sleep(2)
    
    press('enter')
    
    sleep(1)
    
    click(x=1428, y=343)
    
    sleep(1)
    
    click(x=1428, y=343)
    
def spotifyplay():
    
    startfile("C:\\Users\\BRIGHT SCHOOL\\AppData\\Roaming\\Spotify\\Spotify.exe")
    
    sleep(1)
    
    click(x=1020, y=968)
    
def spotifypause():
    
    startfile("C:\\Users\\BRIGHT SCHOOL\\AppData\\Roaming\\Spotify\\Spotify.exe")

    sleep(1)
    
    click(x=1020, y=968)
    
def spitifynext():
    
    startfile("C:\\Users\\BRIGHT SCHOOL\\AppData\\Roaming\\Spotify\\Spotify.exe")
    
    sleep(2)
    
    click(x=1104, y=974)
    
def sotifyprevios():
    startfile("C:\\Users\\BRIGHT SCHOOL\\AppData\\Roaming\\Spotify\\Spotify.exe")
    
    sleep(2)
    
    click(x=934, y=980)
    
def spotifysearch(bam):
    startfile("C:\\Users\\BRIGHT SCHOOL\\AppData\\Roaming\\Spotify\\Spotify.exe")
    
    sleep(5)
    
    click(x=136, y=179)
    
    sleep(1)
    
    click(x=1097, y=59)
    
    sleep(1)
    
    write(bam)   

def snapchat(nim='shlok', msge='Hello'):
    webbrowser.open("https://www.snapchat.com/web/")
    sleep(7)
    click(x= 131, y= 347)
    sleep(1)
    click(x= 131, y= 347)
    write(nim)
    sleep(2)
    click(x= 249, y= 433)
    sleep(2)
    write(msge)
    sleep(1)
    press('enter')
    
def snapchatcall(nmeai):
    webbrowser.open("https://www.snapchat.com/web/")
    sleep(7)
    click(x= 131, y= 347)
    sleep(1)
    click(x= 131, y= 347)
    write(nmeai)
    sleep(2)
    click(x= 249, y= 433)
    sleep(2)
    click(x= 1825, y= 174)
    
def snapchatvideocall(nmeai):
    webbrowser.open("https://www.snapchat.com/web/")
    sleep(7)
    click(x= 131, y= 347)
    sleep(1)
    click(x= 131, y= 347)
    write(nmeai)
    sleep(2)
    click(x= 249, y= 433)
    sleep(2)
    click(x= 1764, y= 171)
    

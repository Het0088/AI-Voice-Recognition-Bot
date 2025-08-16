from os import startfile
from pyautogui import click
from keyboard import press
from keyboard import write
from time import sleep
import webbrowser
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
snapchat()
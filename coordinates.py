import pyautogui
from time import sleep
sleep(3)
current_mouse_x, current_mouse_y = pyautogui.position()
print(f"x= {current_mouse_x}, y= {current_mouse_y}")

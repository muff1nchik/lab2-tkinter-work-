from tkinter import *
from PIL import Image, ImageTk #help with image adding
import pygame #for music
import random
import string

MUSIC = "song.mp3"
  

def init_labels(window, txt):
    lbl = Label(window, 
                text="This is the key generator for the last of us",
                font=("Arial", 25),
                bg="#e0e0e0",
                fg="black",
                relief="solid", #shape
                bd = 2, #frame thikness
                padx = 10, pady=10) #margins inside the frame
    lbl.place(relx=0.5, rely=0.1, anchor='center')

    key_lbl = Label(window, 
                    textvariable=txt,
                    font=("Arial", 20, "bold"),
                    bg="#e0e0e0", 
                    fg="black",
                    relief="solid", 
                    bd = 2, 
                    padx = 10, pady=10) 
    key_lbl.place(relx=0.5, rely=0.53, anchor='center')


def key_generator():
    key = ""
    first_num, last_num = random.randint(1, 26), random.randint(1, 26)
    key += f"{first_num:02d} "
    start, end = min(first_num, last_num), max(first_num, last_num)

    letters = string.ascii_uppercase[start:end+1]
    if not letters:
         letters = string.ascii_uppercase[start]
         key += f"{letters*7}"
    else:
        for i in range(1, 7+1):
                key += f"{random.choice(letters)}"
    key += f" {last_num:02d}"
    return key


def init_button(window, txt):
    btn = Button(window,
                text="Generate",
                font=("Arial", 20, "bold"),
                bg="#cfe2f3",
                command=lambda: txt.set(key_generator()))
    btn.place(relx=0.5, rely=0.59, anchor='center')


def init_gui():
    window = Tk()
    window.geometry("500x800")
    window.title("key generator")

    #background
    img = Image.open("img.png")
    img = img.resize((500, 800))
    bg_image = ImageTk.PhotoImage(img)
    background_label = Label(window, image=bg_image)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #music
    pygame.mixer.init()
    pygame.mixer.music.load(MUSIC)
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)

    txt = StringVar(value="Press Generate")

    init_labels(window, txt)
    init_button(window, txt)
    window.mainloop()
    return window


if __name__ == "__main__":
    init_gui()

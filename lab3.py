from tkinter import *
from PIL import Image, ImageTk, ImageSequence #help with image and gif adding
import pygame #for music
import random
import string

MUSIC = "song.mp3"
IMAGE = "img.png"
ANIMATION = "gifka.gif"
BLOCK_SIZE = 7
GEOMETRY_SIZE = "500x800"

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
    first_num, last_num = random.randint(1, len(string.ascii_uppercase)), random.randint(1, len(string.ascii_uppercase))
    key += f"{first_num:02d} "
    start, end = min(first_num, last_num), max(first_num, last_num)

    letters = string.ascii_uppercase[start:end+1]
    if not letters:
         letters = string.ascii_uppercase[start-1]
         key += f"{letters*BLOCK_SIZE}"
    else:
        for i in range(1, BLOCK_SIZE+1):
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

def play_gif(label, frames, delay, index=0):
    frame = frames[index]
    label.configure(image=frame)
    label.image = frame
    next_index = (index + 1) % len(frames)
    label.after(delay, play_gif, label, frames, delay, next_index)


def init_gui():
    window = Tk()
    window.geometry(GEOMETRY_SIZE)
    window.title("key generator")

    #background
    img = Image.open(IMAGE)
    img = img.resize((500, 800))
    bg_image = ImageTk.PhotoImage(img)
    background_label = Label(window, image=bg_image)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)
    window._bg_image = bg_image

    #music
    pygame.mixer.init()
    pygame.mixer.music.load(MUSIC)
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)

    #animation
    gif = Image.open(ANIMATION)
    frames = [ImageTk.PhotoImage(frame.copy().resize((250, 130)))
              for frame in ImageSequence.Iterator(gif)]
    gif_label = Label(window, bd=0, highlightthickness=0)
    gif_label.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
    play_gif(gif_label, frames, delay=100) 

    txt = StringVar(value="Press Generate")

    init_labels(window, txt)
    init_button(window, txt)
    window.mainloop()
    return window


if __name__ == "__main__":
    init_gui()

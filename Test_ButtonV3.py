from tkinter import *
import tkinter.font as font
import customtkinter
from PIL import Image, ImageTk
import subprocess as sp
import sys
import os
import datetime
import time
import threading
import multiprocessing as mp

PATH = os.path.dirname(os.path.realpath(__file__))

customtkinter.set_appearance_mode("system")  # Modes: system (default), light, dark
customtkinter.set_default_color_theme("blue")  # Themes: blue (default), dark-blue, green

class App(customtkinter.CTk):  # create CTk window like you do with the Tk window
   def __init__(self):
      super().__init__()
      #self.overrideredirect(True)
      self.geometry("%dx%d+0+0" % (self.winfo_screenwidth(), self.winfo_screenheight()))
      #self.geometry("1920x1080+0+0")
      self.title("SOFTWARE")

      self.grid_rowconfigure(0, weight=1)
      self.grid_columnconfigure(0, weight=1, minsize=200)
      
      # Frame
      self.frame_1 = customtkinter.CTkFrame(master=self, width=250, height=240, corner_radius=15)
      self.frame_1.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
      self.frame_1.grid_columnconfigure(0, weight=1)
      self.frame_1.grid_columnconfigure(1, weight=1)
      
      # Images
      self.add_play_image = self.load_image("/test_images/play.png", 230)
      self.add_mic_image = self.load_image("/test_images/mic.png", 230)
      self.add_clock_image = self.load_image("/test_images/clock.png", 230)
      
      # Buttons
      self.button_1 = customtkinter.CTkButton(master=self.frame_1, image=self.add_play_image, text="RUN",text_font=("Roboto Medium", -50), height=50, compound="right", command=threading.Thread(target=self.Run_Script).start())
      self.button_1.grid(row=1, column=0, columnspan=2, padx=20, pady=(20, 10), sticky="ew")
      
      self.button_2 = customtkinter.CTkButton(master=self.frame_1, image=self.add_mic_image, text="Speak",text_font=("Roboto Medium", -50), height=200, compound="right", command=threading.Thread(target=self.Speak).start())
      self.button_2.grid(row=2, column=0, columnspan=2, padx=20, pady=(20, 10), sticky="ew")
      
      self.button_3 = customtkinter.CTkButton(master=self.frame_1, image=self.add_clock_image, text="Clock",text_font=("Roboto Medium", -50), height=200, compound="right", command=self.clock)
      self.button_3.grid(row=3, column=0, columnspan=2, padx=20, pady=(20, 10), sticky="ew")
      
      self.optionmenu_1 = customtkinter.CTkOptionMenu(master=self.frame_1, values=["Light", "Dark", "System"], command=self.change_appearance_mode)
      self.optionmenu_1.grid(row=4, column=0, pady=10, padx=20, sticky="w")
      
   def load_image(self, path, image_size):
      """ load rectangular image with path relative to PATH """
      return ImageTk.PhotoImage(Image.open(PATH + path).resize((image_size, image_size)))
   
   def change_appearance_mode(self, new_appearance_mode):
      customtkinter.set_appearance_mode(new_appearance_mode)

   def Run_Script(self):
      print("Running the Code")
      sp.call('python3 SoftwareV9-1.py', shell=True)
   
   p1 = mp.Process(target=Run_Script, args=[1])
         
      
   def Speak(self):
      print("Speaking")
      sp.call('python3 Assistant.py', shell=True)
   
   p2 = mp.Process(target=Speak, args=[1])
         
   def clock(self):
      hour = time.strftime("%I")
      minute = time.strftime("%M")
      second = time.strftime("%S")
      zone = time.strftime("%p")
      
      self.button_3.configure(text=hour + ":" + minute + ":" + second + " " + zone)
      # self.button_3.after(1000)
   
   p2 = mp.Process(target=Speak, args=[1])
      
         
         

if __name__ == '__main__':
   app = App()
   app.state("zoomed")
   app.mainloop()
      
   
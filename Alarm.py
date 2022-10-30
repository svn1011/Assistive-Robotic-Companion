import datetime
import time
import pyttsx3

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170)

def talk(text):
    engine.say(text)
    engine.runAndWait()

alarm1Hour = 8
alarm1Min = 30
alarm2Hour = 12
alarm2Min = 30
alarm3Hour = 18
alarm3Min = 30
      
while True:
   if alarm1Hour==datetime.datetime.now().hour and alarm1Min==datetime.datetime.now().minute:
         talk("Time For Your Medicine, Sir")
         talk("The Medicine is in the First Compartment")
         time.sleep(3)
         continue
   if alarm2Hour==datetime.datetime.now().hour and alarm2Min==datetime.datetime.now().minute:
         talk("Time For Your Medicine, Sir")
         talk("The Medicine is in the Second Compartment")
         time.sleep(3)
         continue
   if alarm3Hour==datetime.datetime.now().hour and alarm3Min==datetime.datetime.now().minute:
         talk("Time For Your Medicine, Sir")
         talk("The Medicine is in the Third Compartment")
         time.sleep(3)
         continue
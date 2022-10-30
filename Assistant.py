import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import os
import webbrowser
import ctypes
from playsound import playsound
import winshell
import subprocess
from gtts import gTTS

listener = sr.Recognizer()
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170)

def wishMe():
    hour = datetime.datetime.now().hour

    if hour >= 0 and hour < 12:

            talk("A Very Good Morning Master" + name_user)
            talk("What can i do for you today.")

    elif hour >= 12 and hour < 15:

            talk("Good Afternoon Master" + name_user)
            talk("what is it that i can do for you")

    else:

        talk("A Pleasant Evening Sir")

def talk(text):
    engine.say(text)
    engine.runAndWait()


def take_command():
    try:
        with sr.Microphone() as source:
            talk('i am listening...')
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()

    except:
        with sr.Microphone() as source:
            talk('i am listening...')
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()

    return command


def run_connor():
    command = take_command()
    # print(command)
    if 'good morning' in command:
        talk('good morning master saavin, the system is looking fresh to assist you today')
    if 'good afternoon' in command:
        talk('good afternoon master saavin, the system is looking fresh to assist you today')
    if 'good evening' in command:
        talk('good evening master saavin, the system is looking fresh to assist you today')
    elif 'Hello' in command:
        wishMe()
    elif 'play' in command:
        song = command.replace('play', '')
        talk("playing" + song)
        pywhatkit.playonyt(song)
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk('Current time is ' + time)
    elif 'date' in command:
        date = datetime.datetime.now().strftime('%B %d, %Y')
        talk('Today is' + date)
    elif 'who is' in command or 'what is' in command:
        info = command.replace('who is', '')
        information = wikipedia.summary(info, 3)
        talk(information)
    elif 'joke' in command:
        talk(pyjokes.get_joke())
    elif 'hey' in command:
        talk('how are you doing sir, i am feeling great with assisting you')
    elif 'summary' in command:
        talk("OK, the system is running smoothly and i found no errors")
        talk("by the way, have you got any assignments to complete?")
    elif 'who am i' in command:
        talk("your name is Currently Saavin")
        talk("you are studying at General Sir John Kotelwala Defense University")
        talk("currently reading for a Bachelors degree in Mechatronics Engineering")
    elif 'wake' in command:
        talk("my system appears to be online and ready sir")
    elif 'who are you' in command:
        talk("I am connor, your personal assistant sir")
        talk("although i am limited, i can still help you in many ways")
    elif "who made you" in command or "who created you" in command:
        talk("I have been created by Saavin Seneveerathna as the Final Year Project Assistant.")
    elif "what's your name" in command:
        talk("My friends call me Connor")
    elif "where is" in command:
        command = command.replace("where is", "")
        location = command
        talk("locating",)
        talk(location)
        webbrowser.open("https://www.google.lk/maps/place/" + location + "")
    elif "how are you" in command:
        talk("I'm fine, glad you asked me that")
    elif 'phone' in command:
        talk("your Guardian's phone number is 0712193931")
    elif 'sickness' in command:
        talk('Currently your are diagnosed with arthritis, so, please be carefull in walking.')
        talk('In any case, I am here to alert the guardian if you meet with an accident, like falling.')
        talk('furthermore, I will assist in remindng you to take your prescribed medicine in time.')
    elif 'medicine' in command:
        talk('You have to take your medicin at eight thirty in the morning, two thirty in the afternoon and seven thirty at night.')
        talk('This should be done daily.')
        talk("Don't worry, I will remind you to take your medicine, everytime.")
    elif 'bye' in command:
        talk('nice talking to you sir')
        talk('i will be going now')
        talk('have a nice day sir')
        

while True:
    run_connor()

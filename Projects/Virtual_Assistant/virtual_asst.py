'''
First we will understand how to get speech recognized ->TTS-->gTTS
pip install gTTS
pip install playsound==1.2.2

#Step 1: Text to Speech and play the audio directly
import gtts
import playsound
from gtts import gTTS #Google Text to Speech
text=gTTS("na favourite player Peddhi Sirrrrr",lang='en',tld="co.in")
#text.save("audio.mp3")
playsound.playsound("audio.mp3")


#Step 2: Speech to text STT ---> speechrecognition
#pip install SpeechRecognition
import speech_recognition as sr
import playsound
from gtts import gTTS
#now we will make use of above module to get module to get a microphone as source
def speak():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Pushpaa ante flower anukuntiva     Fireuuu    Yevva    Thaggedhey ley")
        audio=r.listen(source,phrase_time_limit=15)
#now we can give our input
    data=""
        #now we will give our exception block (try,except)
    try:
        data=r.recognize_google(audio,language="en-US")
        print("You said:"+data)
    except sr.UnknownValueError:
        print("I cannot hear you speak louder")
    except sr.RequestError as e:
        print("Request Failed")
    #return data
    tts=gTTS(data)
    tts.save("first.mp3")
    playsound.playsound("first.mp3")
speak() #pip install pyaudio
'''
#Based on above TTS and STT we create functions
#1)Listen ---->Recognize voice and text will be given as output(STT)
#2)Respond ----> We use gTTS and playsound to hear voice back(TTS)
#3)Actions for your Assistant ---> Conversation,Greeting,Time,
#Open Browser and Open Google Maps,send mail to user....

import webbrowser
from gtts import gTTS
import speech_recognition as sr
import playsound
import os
import time
import re #regular expressions
import uuid#Universal Unique Identifier...
import smtplib
#First lets make our voice to be recognized
def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Pushpaa ante flower anukuntiva     Fireuuu    Yevva    Thaggedhey ley")
        audio=r.listen(source,phrase_time_limit=15)
#now we can give our input
    data=""
        #now we will give our exception block (try,except)
    try:
        data=r.recognize_google(audio,language="en-US")
        print("You said:"+data)
    except sr.UnknownValueError:
        print("I cannot hear you speak louder")
    except sr.RequestError as e:
        print("Request Failed")
    return data


#now we will create respond function
def respond(String):
    print(String)
    tts=gTTS(String)
    tts.save("Speech.mp3")
    filename="Speech%s.mp3"%str(uuid.uuid4())
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)
    
#we will start giving actions to it
def jarvis(data):
    """Give your actions"""
    if"hello" in data:
        listening=True
        respond("cheppu ra maaya")
    if"what are your plans" in data:
        listening=True
        respond("cinema ki podham eti ra maayaa")
    if "always ready" in data:
        listening=True
        respond("kani Ticket ki dabbulu levu ra maayaa")
    if "which time" in data:
        listening=True
        respond(time.ctime())

    elif "open google" in data.casefold():
        listening = True
        url = "https://www.google.com"
        reg_ex = re.search("open google(.*)",data)
        print(reg_ex)
        if reg_ex:
            sub = reg_ex.group(1)
            print(sub)
            url = url + "r/" #rawstrings to map even slashes
        webbrowser.open(url)
        respond("Success")
    elif "locate" in data.casefold():
        listening = True
        webbrowser.open("https://www.google.com/maps/search/"+data.replace("locate",""))
        result = "Located"
        respond("Located {}".format(data.replace("locate","")))
    elif "send mail" in data:
        listening = True
        respond("whom should i send email to?")
        to = listen()
        edict = {"hello":"deepthidasamantharao801@gmail.com",
                 "user":"tejvardhanpolavarapu05@gmail.com"}
        toaddr = edict[to]
        respond("what is the subject?")
        subject = listen()
        respond("what should I tell that person")
        message = listen()
        content = "Suject :{}\n\n{}".format(subject,message)
        mail = smtplib.SMTP("smtp.gmail.com",587)
        mail.starttls()
        mail.login("tejvardhanpolavarapu05@gmail.com","hiuo ivrm coxq pgsx")
        mail.sendmail("deepthidasamantharao801@gmail.com",toaddr,content)
        mail.close()
        respond("Mail sent")
    #Task:system files to opened
    try:
        return listening
    except UnboundLocalError:
        print("Timed out..")
respond("Hey Codegnan how are you")
listening = True
while listening == True:
    data = listen()
    listening = jarvis(data)





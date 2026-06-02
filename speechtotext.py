#speech recognization 
#pip install SpeechRecognition
import speech_recognition as sp
def speech_to_text():
    recognizer=sp.Recognizer()
    with sp.Microphone() as source:
        print("speak something")
        audio=recognizer.listen(source)
    try:
        text=recognizer.recognize_google(audio)
        print("you said : "+ text)
        return text
    except sp.UnknownValueError:
        print("sorry i cannot understand the audio")
    except sp.RequestError as e:
        print("could not request results;{0}".format(e))
speech_to_text()
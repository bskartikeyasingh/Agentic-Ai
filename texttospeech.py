from gtts import gTTS
from deep_translator import GoogleTranslator

def text_to_speech(text, lang="en"):
    speech = gTTS(text=text, lang=lang, slow=False)
    speech.save("output.mp3")

def eng_to_tel(text):
    telugu_text = GoogleTranslator(
        source='en',
        target='te'
    ).translate(text)

    print("Telugu Text:", telugu_text)

    speech = gTTS(
        text=telugu_text,
        lang='te',
        slow=False
    )

    speech.save("telugu.mp3")

text = input("Enter text: ")

text_to_speech(text)

eng_to_tel(text)
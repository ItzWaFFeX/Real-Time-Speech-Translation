import speech_recognition as sr
import pyttsx3
from googletrans import Translator

#initialize tts engine

def speak(text, language='en'):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    #set voice for english
    if language == 'en':
        engine.setProperty('voice', voices[0].id) #default english voice
    else:
        engine.setProperty('voice', voices[1].id) #fall back to another voice
    engine.say(text)
    engine.runAndWait()

#speech to text: recogonize spoken language
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak in english")
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio, language='en-US')
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"API ERROR : {e}")
    return ""

#translate text using googletrans
def translate_text(text, target_language = "es"):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"Translated text: {translation.text}")
    return translation.text

#display language options to user
def display_language_options():
    print("""

    Available Languages:
    1. Spanish (es)
    2. French (fr)
    3. German (de)
    4. Italian (it)
    5. Portuguese (pt)
    """)

    #select language
    choice = input("Select the target language (enter the number): ")
    language_dict = {
        "1": "es",
        "2": "fr",
        "3": "de",
        "4": "it",
        "5": "pt"
    }

    return language_dict.get(choice, "es")

def main():
    #display language options
    target_language = display_language_options()
    #speech to text
    original_text = speech_to_text()
    if original_text:
        #translate text
        translated_text = translate_text(original_text, target_language = target_language)
        #speak translated text
        speak(translated_text, language = "en")
        print("Translation complete.")

if __name__ == "__main__":
    main()
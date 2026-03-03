#import de la bibliothèque pour reconnaitre la voix
import speech_recognition as sr
# import de la bibliothèque pour faire parler l'ordinateur
import pyttsx3
# initialisation du moteur de synthèse vocale
engine = pyttsx3.init()

#Fonction qui permet à l'assistant de parler
def parler(text):
    # Le moteur vocal prononce le texte passer en paramètre
    engine.say(text)
    # Execuition de le parole (obligatoire)
    engine.runAndWait()
#Fonction qui permet à l'assistant d'écouter la voix de l'utilisateur
def ecouter():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("je t'écoute...")
        audio = r.listen(source)
        try:
            return r.recognize_google(audio, language="fr-FR").lower()
        except:
            return ""
import win32com.client
import threading

class VoiceAssistant:

    def __init__(self):

        self.speaker = win32com.client.Dispatch("SAPI.SpVoice")

    def speak(self, text):

        def run():

            print("Assistant:", text)

            self.speaker.Speak(text)

        thread = threading.Thread(target=run)

        thread.daemon = True

        thread.start()
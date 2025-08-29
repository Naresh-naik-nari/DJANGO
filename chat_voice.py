import speech_recognition as sr
import pyttsx3

# Initialize speech engine
engine = pyttsx3.init()

# Function to speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen and convert speech to text
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Speak something...")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"🗣️ You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I did not understand that.")
            return ""
        except sr.RequestError:
            speak("Sorry, my speech service is down.")
            return ""

# Chatbot response logic
def chatbot_response(msg):
    if "hello" in msg:
        return "Hello! How can I help you?"
    elif "name" in msg:
        return "I am your voice assistant."
    elif "bye" in msg:
        return "Goodbye! Have a nice day."
    elif "fuck you" in msg:
        return "fuck you"
    else:
        return "I don't understand that."

# Main loop
while True:
    text = listen()
    if text:
        response = chatbot_response(text)
        print(f"🤖 Bot: {response}")
        speak(response)
        if "bye" in text:
            break



# import pyttsx3
# # Initialize text-to-speech engine
# engine = pyttsx3.init()

# # Function to speak
# def speak(text):
#     engine.say(text)
#     engine.runAndWait()

# # Simple chatbot logic
# def chatbot_response(message):
#     if "hello" in message:
#         return "Hello! How can I help you?"
#     elif "your name" in message:
#         return "I am your voice assistant."
#     elif "bye" in message:
#         return "Goodbye! Have a great day."
#     else:
#         return "Sorry, I don't understand that."

# # Main loop
# while True:
#     user_input = input("You: ")
#     reply = chatbot_response(user_input.lower())
#     print(f"Bot: {reply}")
#     speak(reply)
    
#     if "bye" in user_input.lower():
#         break

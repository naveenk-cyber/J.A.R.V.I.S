import pyttsx3  # Text-to-speech conversion library
import speech_recognition as sr  # For recognizing speech input
import datetime  # To get current date and time
import os  # For interacting with the operating system
import wikipedia  # For fetching information from Wikipedia
import pywhatkit  # For playing YouTube videos
import pyautogui  # For GUI automation like typing and keypresses
import pyjokes  # For fetching random jokes
import webbrowser  # For opening web pages

# Initialize the text-to-speech engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')  # Get available voices
engine.setProperty('voices', voices[0].id)  # Set the default voice to the first available

# Function to convert text to speech
def speak(audio, rate=150):
    engine.setProperty('rate', rate)  # Set the speaking rate (speed)
    engine.say(audio)  # Queue the text to be spoken
    engine.runAndWait()  # Speak the queued text

# Function to handle speech recognition and return the recognized text
def commands():
    r = sr.Recognizer()  # Initialize the recognizer
    with sr.Microphone() as source:  # Use the microphone as the audio source
        print("Listening....")
        r.pause_threshold = 0.5  # Wait before considering the user is done speaking
        r.adjust_for_ambient_noise(source, duration=2)  # Adjust for background noise
        r.dynamic_energy_threshold = True  # Dynamically adjust to background noise levels
        audio = r.listen(source)  # Capture the audio input

    try:
        print("Wait for a few seconds.....")
        query = r.recognize_google(audio, language='en-in')  # Recognize speech using Google API
        print(f"You just said: {query}\n")
        return query.lower()  # Return the recognized text in lowercase

    except Exception as e:
        print("Please tell me again boss..", e)
        speak("Please tell me again boss...")
        return "none"  # Return "none" if recognition fails

# Function to greet the user based on the current time
def wishings():
    hour = int(datetime.datetime.now().hour)  # Get the current hour
    if hour >= 0 and hour < 12:
        print("Good morning Boss")
        speak("Good morning Boss")
    elif hour >= 12 and hour < 17:
        print("Good afternoon Boss")
        speak("Good afternoon Boss")
    elif hour >= 17 and hour < 21:
        print("Good evening Boss")
        speak("Good evening Boss")
    else:
        print("Good night Boss")
        speak("Good night Boss")

# Function to perform a Google search
def search_web(query):
    speak("Searching the web for your query.")
    webbrowser.open(f"https://www.google.com/search?q={query}")  # Open the search query in a browser

# Function to fetch the latest news
def get_news():
    try:
        speak("Fetching the latest news.")
        webbrowser.open("https://news.google.com")  # Open the Google News page
    except Exception as e:
        speak("Sorry, I could not fetch the news.")
        print(e)

# Main program starts here
if __name__ == "__main__":
    wishings()  # Call the greeting function

    while True:
        query = commands().lower()  # Capture user command

        if 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")  # Get current time
            speak(f"Boss, the time is {strTime}")
            print(strTime)

        elif 'open' in query:
            app_name = query.replace("open", "").strip().lower()  # Extract the app name
            app_paths = {
                "google chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
                "microsoft edge": "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe"
            }
            if app_name in app_paths:
                speak(f"Opening {app_name}")
                os.startfile(app_paths[app_name])  # Open the application
            else:
                speak(f"I couldn't find {app_name} on this system")

        elif 'wikipedia' in query:
            speak("Searching in Wikipedia")
            try:
                query = query.replace("wikipedia", '')  # Remove 'wikipedia' from the query
                results = wikipedia.summary(query, sentences=2)  # Get a brief summary from Wikipedia
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except:
                speak("No results found.")

        elif 'play' in query:
            play_query = query.replace('play', '')  # Extract the search term for YouTube
            speak("Playing" + play_query)
            pywhatkit.playonyt(play_query)  # Play the video on YouTube

        elif 'search' in query:
            search_query = query.replace('search', '').strip()  # Extract the search term
            search_web(search_query)  # Perform a web search

        elif 'news' in query:
            get_news()  # Fetch the latest news

        elif 'type' in query:
            speak("Please tell me, boss, what should I write.")
            while True:
                type_query = commands()  # Capture the text to type
                if type_query == "exit typing":
                    speak("Done boss")
                    break  # Exit typing mode
                else:
                    pyautogui.write(type_query)  # Type the captured text

        elif "minimize the window" in query or "minimise the window" in query:
            print("Command recognized: minimize the window")
            speak("Minimizing the window")
            pyautogui.hotkey('win', 'down')  # Minimize the current window

        elif "maximize the window" in query or "maximise the window" in query:
            print("Command recognized: maximize the window")
            speak("Maximizing the window")
            pyautogui.hotkey('win', 'up')  # Maximize the current window

        elif "close the window" in query:
            print("Command recognized: close the window")
            speak("Closing the window")
            pyautogui.hotkey('alt', 'f4')  # Close the current window

        elif "joke" in query:
            joke_query = pyjokes.get_joke()  # Fetch a random joke
            print(joke_query)
            speak(joke_query)  # Tell the joke

        elif 'exit' in query or 'quit' in query:
            print("Goodbye, have a great day Boss!")
            speak("Goodbye, have a great day Boss!")
            break  # Exit the program


import streamlit as st
import speech_recognition as sr
from gtts import gTTS
import os
from dotenv import load_dotenv
from google import genai  # correct import

load_dotenv()
client = genai.Client(api_key=os.getenv("GENAI_API_KEY"))

st.title("Voice Assistant with Generative AI")
st.write("Speak to the assistant and get AI-generated responses!")

if st.button("Start speaking"):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Listening... please speak into the microphone.")
        audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)

    try:
        text = recognizer.recognize_google(audio)
        st.success(f"You said: {text}")

        # Generate AI response
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"You are a helpful assistant. Respond to the following query: {text}",
            config={"temperature": 0.7, "max_output_tokens": 300}
        )
        ai_reply = response.text
        st.write(f"AI Response: {ai_reply}")

        # Convert AI response to speech
        tts = gTTS(ai_reply)
        tts.save("response.mp3")
        audio_file = open("response.mp3", "rb")
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format="audio/mp3")

    except sr.UnknownValueError:
        st.error("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        st.error(f"Could not request results; {e}")
    except Exception as e:
        st.error(f"An error occurred: {e}")


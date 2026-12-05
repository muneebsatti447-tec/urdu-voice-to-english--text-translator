import os
import subprocess
import tempfile
import time

import speech_recognition as sr
import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator

st.set_page_config(page_title="Converter", page_icon="🎙️", layout="centered")


def to_wav(data, suffix):
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as f:
        f.write(data)
        src = f.name
    if suffix == ".wav":
        return src, [src]
    dst = src + ".wav"
    subprocess.run(
        ["ffmpeg", "-y", "-i", src, "-ar", "16000", "-ac", "1", dst],
        capture_output=True,
        check=True,
    )
    return dst, [src, dst]


def recognize(wav_path):
    recognizer = sr.Recognizer()
    with sr.AudioFile(wav_path) as audio_file:
        audio = recognizer.record(audio_file)
    return recognizer.recognize_google(audio, language="ur-PK")


def translate(text):
    for attempt in range(2):
        try:
            return GoogleTranslator(source="ur", target="en").translate(text)
        except Exception:
            time.sleep(1.5)
    try:
        return MyMemoryTranslator(source="ur-PK", target="en-GB").translate(text)
    except Exception:
        return None


st.title("Converter")
st.write("Record or upload Urdu audio and get the English text in seconds.")

tab_mic, tab_file = st.tabs(["🎤 Record", "📁 Upload"])
with tab_mic:
    recorded = st.audio_input("Speak in Urdu")
with tab_file:
    uploaded = st.file_uploader("Upload an audio file", type=["mp3", "wav", "m4a"])

source = recorded or uploaded

if st.button("Convert", type="primary", disabled=source is None):
    temp_files = []
    try:
        start = time.time()
        suffix = os.path.splitext(getattr(source, "name", ""))[1].lower() or ".wav"
        with st.spinner("Converting..."):
            wav_path, temp_files = to_wav(source.read(), suffix)
            urdu = recognize(wav_path)
            english = translate(urdu)
        st.session_state["urdu"] = urdu
        st.session_state["english"] = english
        st.session_state["seconds"] = round(time.time() - start, 1)
    except FileNotFoundError:
        st.error("FFmpeg was not found. It is needed for mp3 and m4a files. Record with the mic or upload a .wav file instead.")
    except sr.UnknownValueError:
        st.error("Could not understand the audio. Speak clearly and try again.")
    except sr.RequestError:
        st.error("Could not reach the speech service. Check your internet connection.")
    except Exception as e:
        st.error(f"Something went wrong: {e}")
    finally:
        for p in temp_files:
            if os.path.exists(p):
                os.remove(p)

if "urdu" in st.session_state:
    st.caption(f"Done in {st.session_state['seconds']} seconds")
    if st.session_state["english"]:
        st.subheader("English Text")
        st.text_area("English", st.session_state["english"], height=150, label_visibility="collapsed")
        st.download_button("Download English as .txt", st.session_state["english"], file_name="translation.txt")
    else:
        st.warning("The Urdu text was recognized, but the translation service is busy right now. Wait a few minutes and press Convert again.")
    st.subheader("Urdu Text")
    st.text_area("Urdu", st.session_state["urdu"], height=120, label_visibility="collapsed")

st.caption("Audio and text are processed by free Google services. Do not use this for private recordings.")
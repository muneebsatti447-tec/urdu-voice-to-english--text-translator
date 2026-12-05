import streamlit as st

st.set_page_config(page_title="Urdu Voice to English", page_icon="🎙️", layout="centered")

st.title("🎙️ Urdu Voice → English Text")
st.subheader("Speak in Urdu. Get English text instantly.")

st.write(
    "A private voice translation tool that runs entirely on your own computer. "
    "Record your voice or upload an audio file, and get the English text in seconds."
)

if st.button("Start converting →", type="primary"):
    st.switch_page("pages/1_Converter.py")

st.divider()

st.header("How it works")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("### 1. Speak")
    st.write("Record Urdu with your microphone or upload an mp3, wav or m4a file.")
with c2:
    st.markdown("### 2. Listen")
    st.write("Whisper listens to the audio and understands the Urdu speech.")
with c3:
    st.markdown("### 3. Read")
    st.write("The English text appears on screen. Copy it or download it.")

st.divider()

st.header("Why use it")
st.markdown(
    """
- **Private:** audio never leaves your computer
- **Free:** no API key, no subscription
- **Offline:** works without internet after the first model download
- **Simple:** no sign-up, just speak and convert
"""
)

st.caption("Built with OpenAI Whisper, FFmpeg and Streamlit.")
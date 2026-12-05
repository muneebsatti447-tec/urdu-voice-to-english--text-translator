🎙️ Urdu Voice to English Text
A fast, good-looking web app that converts Urdu speech into English text. Record your voice or upload an audio file and get the recognized Urdu text and its English translation in a few seconds. No API key, no account and no model download required.
Features
Record Urdu speech from the microphone or upload .wav, .mp3, .m4a files
Shows both the recognized Urdu text and the English translation
Typically finishes in a few seconds
Download the English result as a .txt file
Automatic retry and fallback translation service if one is busy
Modern dark UI with a two-page layout (Home and Converter)
Lightweight: only three Python packages
How it works
Urdu audio  →  speech recognition (Urdu text)  →  translation (English text)
The audio is converted to WAV (using FFmpeg when needed).
SpeechRecognition turns the Urdu speech into Urdu text using Google's free web speech service.
deep-translator translates the Urdu text into English (Google Translate first, MyMemory as a fallback).
Requirements
Requirement	Details
Operating system	Windows 10/11, macOS or Linux
Python	3.9 or newer (3.12 recommended)
Internet	Required while using the app
FFmpeg	Needed only for .mp3 and .m4a uploads. Mic recordings and .wav files work without it
Microphone	Only needed if you record directly
Python packages

Listed in requirements.txt:

SpeechRecognition
deep-translator
streamlit>=1.40
Installation
1. Get the code
bash
git clone https://github.com/your-username/urdu-voice-to-english.git
cd urdu-voice-to-english

Or click Code → Download ZIP on GitHub, extract it, and open the folder in a terminal.

2. Create a virtual environment (recommended)

Windows

bash
python -m venv venv
venv\Scripts\activate

macOS / Linux

bash
python3 -m venv venv
source venv/bin/activate

You should see (venv) at the start of your terminal line.

On Windows PowerShell, if activation is blocked, run Set-ExecutionPolicy -Scope CurrentUser RemoteSigned once, then activate again.

3. Install the packages
bash
pip install -r requirements.txt
4. Install FFmpeg (optional, for mp3 and m4a files)
OS	Command
Windows	winget install ffmpeg
macOS	brew install ffmpeg
Ubuntu/Debian	sudo apt install ffmpeg

Close and reopen your terminal afterwards, then check with ffmpeg -version.

Running the app

From the project folder (with the virtual environment active):

bash
streamlit run Home.py

The app opens in your browser at http://localhost:8501. If it does not open automatically, paste that address into your browser.

Always start the app with Home.py. Streamlit finds the second page automatically from the pages folder.

If Streamlit asks for an email on the first launch, press Enter to skip.

Stopping the app: press Ctrl + C in the terminal.
How to use it
On the Home page, click Start converting (or choose Converter in the sidebar).
Pick one of the tabs:
Record: click the microphone, speak in Urdu, then stop the recording.
Upload: drop or select an .mp3, .wav or .m4a file.
Click Convert.
Read the English text, and the recognized Urdu text below it.
Click Download English as .txt to save the result.

Tips for better results: speak clearly, keep background noise low, and use clips shorter than about one minute.
Privacy

Your audio is sent to Google's speech service and the recognized text is sent to translation services (Google Translate or MyMemory). Do not use the app for private or sensitive recordings.
Troubleshooting
Problem	Fix
pip is not recognized	Use python -m pip install -r requirements.txt.
streamlit is not recognized	Use python -m streamlit run Home.py.
No module named ...	Activate the virtual environment and run pip install -r requirements.txt again.
Streamlit requires raw Python (.py) files	The command has a typo. Use exactly streamlit run Home.py.
PowerShell blocks Activate.ps1	Run Set-ExecutionPolicy -Scope CurrentUser RemoteSigned.
"FFmpeg was not found"	Install FFmpeg and restart the terminal, or use the mic or a .wav file.
"Could not understand the audio"	Speak clearly, reduce noise, and try a shorter clip.
"Could not reach the speech service"	Check your internet connection and try again later.
"Translation service is busy"	Too many requests. Wait a few minutes before pressing Convert again.
Microphone does not work	Allow microphone access for the page in your browser settings.
st.audio_input not found	Run pip install -U streamlit.
Converter page missing in sidebar	Make sure 1_Converter.py is inside a folder named pages, next to Home.py.
Colors look different	Restart the app so .streamlit/config.toml is loaded.
Project structure
urdu-voice-to-english/
├── Home.py                 # Page 1: landing page
├── styles.py               # Shared CSS styling
├── pages/
│   └── 1_Converter.py      # Page 2: voice converter
├── .streamlit/
│   └── config.toml         # Theme colors
├── requirements.txt        # Python dependencies
├── packages.txt            # System packages for hosting (ffmpeg)
├── .gitignore
├── LICENSE
└── README.md

# 🎙️ Urdu Voice to English Text Converter

A fast, lightweight, and modern web application that converts **Urdu speech into English text**. You can record your voice directly through your microphone or upload an audio file to get the recognized Urdu text along with its English translation in just a few seconds.

No API key, user account, or model download required!

Demo Vedio: https://github.com/user-attachments/assets/be5d0466-3139-4c51-a109-79daf315904e


## ✨ Features

- 🎤 **Voice Recording:** Record Urdu speech directly using your microphone.
- 📁 **Audio Upload:** Upload `.wav`, `.mp3`, and `.m4a` audio files.
- 🌐 **Urdu Speech Recognition:** Converts spoken Urdu into written Urdu text.
- 🔤 **English Translation:** Automatically translates recognized Urdu text into English.
- ⚡ **Fast Processing:** Typically completes conversion within a few seconds.
- 📥 **Download Results:** Download the English translation as a `.txt` file.
- 🔄 **Automatic Fallback:** Uses an alternative translation service if the primary service is unavailable.
- 🌙 **Modern Dark UI:** Attractive dark-themed interface with a two-page layout.
- 🪶 **Lightweight:** Requires only three Python packages.

## 🔄 How It Works

The application follows a simple three-step process:

**Urdu Audio → Speech Recognition → English Translation**

1. Record Urdu speech or upload an audio file.
2. The audio is processed and converted into Urdu text.
3. The recognized Urdu text is translated into English.
4. View both Urdu and English results.
5. Download the English translation as a text file.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| SpeechRecognition | Urdu speech recognition |
| deep-translator | Urdu-to-English translation |
| Google Speech Recognition | Speech-to-text service |
| Google Translate | Primary translation service |
| MyMemory | Backup translation service |
| FFmpeg | Audio format conversion |

## 💻 Requirements

- Windows 10/11, macOS, or Linux
- Python 3.9 or newer (Python 3.12 recommended)
- Internet connection
- FFmpeg (required only for MP3 and M4A uploads)
- Microphone (required only for direct voice recording)

### Python Dependencies

The project uses the following packages:

```txt
SpeechRecognition
deep-translator
streamlit>=1.40
```

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/urdu-voice-to-english.git
```

Navigate to the project directory:

```bash
cd urdu-voice-to-english
```

Alternatively, download the ZIP file from GitHub and extract it.

### 2. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg (Optional)

FFmpeg is required only when uploading MP3 or M4A audio files.

| Operating System | Installation Command |
|---|---|
| Windows | `winget install ffmpeg` |
| macOS | `brew install ffmpeg` |
| Ubuntu/Debian | `sudo apt install ffmpeg` |

After installation, restart your terminal and verify:

```bash
ffmpeg -version
```

## ▶️ Run the Application

From the project directory, execute:

```bash
streamlit run Home.py
```

The application will open in your browser:

**http://localhost:8501**

If the browser does not open automatically, copy the URL and paste it into your browser.

**Important:** Always start the application using `Home.py`. Streamlit automatically detects the Converter page inside the `pages` folder.

To stop the application, press:

```bash
Ctrl + C
```

## 📖 How to Use

1. Open the application in your browser.
2. Navigate to the Home page.
3. Click **Start Converting** or select Converter from the sidebar.
4. Choose one of the available options:

**Option 1: Record Audio**
- Open the Record tab.
- Allow microphone access.
- Speak clearly in Urdu.
- Stop the recording and click Convert.

**Option 2: Upload Audio**
- Open the Upload tab.
- Select an MP3, WAV, or M4A file.
- Click Convert.

5. View the recognized Urdu text.
6. Read the English translation.
7. Click **Download English as .txt** to save your result.

## 📂 Project Structure

```text
urdu-voice-to-english/
│
├── Home.py
├── styles.py
│
├── pages/
│   └── 1_Converter.py
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── packages.txt
├── .gitignore
├── LICENSE
└── README.md
```

## 🔒 Privacy & Security

This application uses online speech recognition and translation services.

- Audio is sent to Google's speech recognition service.
- Recognized Urdu text is sent to Google Translate or MyMemory.
- An active internet connection is required.

**Privacy Notice:** Avoid uploading private, confidential, or sensitive audio recordings because external services process your audio and text.

## 💡 Tips for Better Results

- Speak clearly and at a normal speed.
- Keep background noise to a minimum.
- Use good-quality audio recordings.
- Prefer audio clips shorter than one minute.
- Ensure you have a stable internet connection.

## 🐛 Troubleshooting

| Problem | Solution |
|---|---|
| `pip is not recognized` | Use `python -m pip install -r requirements.txt` |
| `streamlit is not recognized` | Use `python -m streamlit run Home.py` |
| `No module named ...` | Activate the virtual environment and reinstall dependencies. |
| Streamlit requires raw Python files | Run `streamlit run Home.py` instead of an incorrect command. |
| PowerShell blocks activation | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| FFmpeg was not found | Install FFmpeg and restart the terminal. |
| Could not understand the audio | Speak clearly, reduce background noise, and try a shorter recording. |
| Could not reach speech service | Check your internet connection and try again. |
| Translation service is busy | Wait a few minutes and try again. |
| Microphone does not work | Allow microphone access in your browser settings. |
| `st.audio_input` not found | Update Streamlit using `python -m pip install -U streamlit`. |
| Converter page missing | Make sure `1_Converter.py` is inside the `pages` folder. |
| Theme colors look different | Restart the application and check `.streamlit/config.toml`. |

## 🎯 Project Purpose

The main purpose of this project is to make Urdu speech easier to understand and convert into English text. It provides a simple and user-friendly solution for students, professionals, and everyday users who want to convert spoken Urdu into written English.

## 👨‍💻 Developer

**Muhammad Muneeb**

Python Developer | Web Developer | Computer Science Student

## 📜 License

This project is licensed under the MIT License. See the `LICENSE` file for more information.

---

⭐ **If you find this project useful, don't forget to give this repository a Star!**

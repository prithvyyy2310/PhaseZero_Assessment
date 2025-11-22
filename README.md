# Video Communication Insights Analyser

A local, offline tool that analyzes communication clarity from any public video URL.
The app extracts audio, transcribes speech using **Faster-Whisper**, and evaluates clarity & focus using a fully local **LLM (Ollama + Qwen2.5)**.

---

## **Table of Contents**

1. Project Overview
2. Features
3. Tech Stack
4. Project Structure
5. Installation
6. Setup (FFmpeg + Ollama)
7. Running the Application
8. How It Works
9. Requirements
10. Notes & Limitations

---

## **Project Overview**
The Video Communication Insights Analyzer is a Python-based application that:

1. Accepts a public video URL (YouTube, Loom, MP4, etc.)
2. Extracts high-quality audio using yt-dlp
3. Transcribes speech locally using Faster-Whisper
4. Analyzes the transcript using a local LLM through Ollama
5. Outputs:
    * Clarity Score (0–100%)
    * Communication Focus (1 sentence)
    * Full transcript
    * The app runs on Streamlit, providing a simple, interactive UI.

---

## **Features**

1. Accepts any public video URL.
2. Extracts audio locally using **yt-dlp**.
3. Offline transcription via **Faster-Whisper**.
4. Offline LLM evaluation using **Ollama (Qwen2.5)**
5. Outputs **clarity score** + **communication focus**.
6. Simple **Streamlit web interface**.

---

## **Tech Stack**
* **UI** - Streamlit
* **Video/Audio Extraction** - yt-dlp + FFmpeg
* **Transcription** - Faster-Whisper
* **Language Model** - Ollama + Qwen2.5
* **Backend** - Python

---

## **Project Structure**
PhaseZero/
│
├── app.py               # Streamlit UI + backend logic
├── requirements.txt     # Dependencies
└── README.md            # Documentation

## **Installation & Setup**

1. **Install dependencies**

```bash
pip install -r requirements.txt
```
2. **Install FFmpeg**

Download from: https://ffmpeg.org/

3. **Install Ollama**

Download from: https://ollama.com/

Then pull the model:

```bash
ollama pull qwen2.5:1.5b-instruct
```

4. **Run the app**

```bash
streamlit run app.py
```
The app opens at:
http://localhost:8501


## **How it Works?**

1. **URL Input**
User enters any public video URL.

2. **Audio Extraction**
yt-dlp downloads the best available audio stream.

3. **Transcription**
The audio is transcribed using Faster-Whisper.

4. **LLM Analysis**
The transcript is passed to LLM (Ollama), which returns in JSON format

5. **Display Results**
Results are displayed using Streamlit. Metrics such as  Clarity Score and Communication Focus.

## **System Requirements**
The following software and Python libraries are required to run the application successfully:

**System Requirements**
- Windows / macOS / Linux
- 8 GB RAM minimum (Whisper + LLM)
- FFmpeg installed locally
    - Required for audio extraction.
    - Download from: https://www.gyan.dev/ffmpeg/builds/
- Ollama installed locally
    - Download from: https://ollama.com

**Install Python Requirements as per requirements.txt file**
- Which contains:
    1. streamlit
    2. yt-dlp
    3. faster-whisper
    4. ffmpeg-python

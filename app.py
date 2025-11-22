import streamlit as st
import os
import tempfile
import json
from yt_dlp import YoutubeDL
from faster_whisper import WhisperModel
import subprocess

def downloadAudio(url:str) -> str:
    #Creating a temporary file to store the downloaded video
    #dir name will be prefixed with "video_"
    temp_dir = tempfile.mkdtemp(prefix="video_")
    ydl_opts = {
        "format": "bestaudio/best",
        #output template - stores the downloaded file inside this dir
        #replaces (ext) with respective format like mp4 / mp3
        "outtmpl": os.path.join(temp_dir, "video.%(ext)s"),
        "ffmpeg_location": r"C:\ffmpeg\ffmpeg-2025-11-17-git-e94439e49b-full_build\bin",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3"
                #Extracts the audio from the video in mp3 format irrespective of the video format
            }
        ],
        "quiet": False
    }
    with YoutubeDL(ydl_opts) as ydl:
        #Downloads the video from the given URL
        info = ydl.extract_info(url, download = True)
        #Saves the file
        base = ydl.prepare_filename(info)
        #after converting to audio file, we need to add the extension as ".mp3"
        audio_path = os.path.splitext(base)[0] + '.mp3'
    return audio_path


def transcribe_audio(audio_path:str) -> str:
    model = WhisperModel("small", device = "cpu", compute_type = "int8")
    segments, info = model.transcribe(audio_path)
    transcript = ""
    for segment in segments:
        transcript += segment.text + " " 
    return transcript.strip()

def analyse_transcript(transcript: str) -> dict:
    prompt = f'''Check this out. {transcript}
        Return the results in JSON format:
        {{
            "clarity_score": <number between 0 and 100>,
            "communication_focus": "<one concise sentence>"
        }}
    '''

    process = subprocess.Popen(
        ["ollama", "run", "qwen2.5:1.5b-instruct"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    output, error = process.communicate(prompt)

    try:
        start = output.index("{")
        end = output.rindex("}") + 1
        json_str = output[start:end]
        return json.loads(json_str)
    except:
        raise ValueError("Could not parse model output: " + output)


def analyze_video(url: str):
    audio_path = downloadAudio(url)
    transcript = transcribe_audio(audio_path)
    metrics = analyse_transcript(transcript)
    return transcript, metrics



st.title("🎙️ Video Communication Analyzer")
st.write("Upload a YouTube/Loom/MP4 URL. Whisper & Ollama run fully offline.")

url = st.text_input("Enter a public video URL:")

if st.button("Analyze"):
    if not url.strip():
        st.error("Please enter a valid video URL.")
    else:
        with st.spinner("Downloading audio from video..."):
            audio_path = downloadAudio(url)

        with st.spinner("Transcribing using Whisper..."):
            transcript, metrics = analyze_video(url)

        st.subheader("📄 Transcript")
        st.text_area("Full Transcript", transcript, height=300)

        st.subheader("📊 Communication Metrics")
        st.write(f"**Clarity Score:** {metrics['clarity_score']}%")
        st.write(f"**Communication Focus:** {metrics['communication_focus']}")

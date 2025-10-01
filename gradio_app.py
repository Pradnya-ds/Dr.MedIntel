# voice_of_the_patient.py
import requests
from voice_of_the_patient import transcribe_audio
query_system_prompt = """
You are a medical AI assistant. Analyze the input image and/or audio transcription and provide a medical opinion in simple terms. Keep the response under 2 sentences. Do not sound like an AI; speak like a real doctor.
"""


def transcribe_with_groq(GROQ_API_KEY, audio_filepath, stt_model="whisper-large-v3"):
    endpoint = "https://api.groq.com/openai/v1/audio/transcriptions"

    with open(audio_filepath, "rb") as audio_file:
        files = {
            "file": audio_file,
            "model": (None, stt_model)
        }

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}"
        }

        response = requests.post(endpoint, headers=headers, files=files)

        if response.status_code == 200:
            return response.json()["text"]
        else:
            raise Exception(f"Groq API error: {response.status_code} - {response.text}")


# voice_of_the_doctor.py
import os
import platform
import subprocess
from elevenlabs.client import ElevenLabs

def text_to_speech_with_elevenlabs(input_text, output_filepath):
    print("\U0001F501 Generating audio with ElevenLabs...")
    client = ElevenLabs(api_key=os.environ.get("ELEVENLABS_API_KEY"))
    audio = client.generate(
        text=input_text,
        voice="Aria",
        output_format="mp3_22050_32",
        model="eleven_turbo_v2"
    )
    with open(output_filepath, "wb") as f:
        f.write(b"".join(audio))  # Properly handle audio generator

    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":
            subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])
        elif os_name == "Linux":
            subprocess.run(['aplay', output_filepath])
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")


# gradio_app.py
import os
import gradio as gr
from dotenv import load_dotenv

from brain_of_the_doctor import encode_image, analyze_image_with_query
from voice_of_the_patient import transcribe_with_groq
from voice_of_the_doctor import text_to_speech_with_elevenlabs

load_dotenv()

system_prompt = """You have to act as a professional doctor, i know you are not but this is for learning purpose. 
What's in this image? Do you find anything wrong with it medically? 
If you make a differential, suggest some remedies for them. Donot add any numbers or special characters in 
your response. Your response should be in one long paragraph. Also always answer as if you are answering to a real person.
Donot say 'In the image I see' but say 'With what I see, I think you have ....'
Dont respond as an AI model in markdown, your answer should mimic that of an actual doctor not an AI bot, 
Keep your answer concise (max 2 sentences). No preamble, start your answer right away please."""

def process_inputs(audio_filepath, image_filepath):
    try:
        print("✅ Entered process_inputs()")
        print(f"Audio File Path: {audio_filepath}")
        print(f"Image File Path: {image_filepath}")

        transcription = transcribe_audio(audio_filepath)
        print("📝 Transcription Complete:", transcription)

        if image_filepath is not None:
            print("🖼️ Image Provided. Analyzing...")
            response = analyze_image_with_query(
                query_system_prompt + transcription,
                encoded_image=image_filepath,
                model="llama-3.2-11b-vision-preview"
            )
            print("🤖 Image Analysis Complete:", response)
        else:
            response = "No image provided for analysis."

        output_audio_path = "final_response.mp3"
        print("🎤 Converting Text to Speech...")
        text_to_speech_with_elevenlabs(
            input_text=response,
            output_filepath=output_audio_path
        )
        print("🎧 TTS Complete. Audio saved to", output_audio_path)

        return transcription, response, output_audio_path

    except Exception as e:
        print("❌ ERROR in process_inputs():", e)
        return "Error", "Error", "Error"

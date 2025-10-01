# ---------- voice_of_the_patient.py ----------
import os
import requests

def transcribe_with_groq(GROQ_API_KEY, audio_filepath, stt_model="whisper-large-v3"):
    with open(audio_filepath, "rb") as f:
        audio_bytes = f.read()

    response = requests.post(
        url="https://api.groq.com/openai/v1/audio/transcriptions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}"
        },
        files={"file": (os.path.basename(audio_filepath), audio_bytes, "audio/wav")},
        data={"model": stt_model}
    )

    if response.status_code != 200:
        raise Exception(f"Transcription failed: {response.text}")

    return response.json()["text"]


# ---------- voice_of_the_doctor.py ----------
import os
import requests
from dotenv import load_dotenv

load_dotenv()

ELEVEN_API_KEY = os.getenv("ELEVEN_API_KEY")
VOICE_ID = os.getenv("ELEVEN_VOICE_ID")  # You can hardcode or pass as an argument

def text_to_speech_with_elevenlabs(input_text, output_filepath):
    print("\U0001F501 Generating audio with ElevenLabs...")

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"
    headers = {
        "xi-api-key": ELEVEN_API_KEY,
        "Content-Type": "application/json",
        "accept": "audio/mpeg"
    }

    data = {
        "text": input_text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.5
        }
    }

    response = requests.post(url, json=data, headers=headers)

    if response.status_code != 200:
        raise Exception(f"TTS failed: {response.text}")

    with open(output_filepath, "wb") as f:
        f.write(response.content)

    return output_filepath


# ---------- gradio_app.py ----------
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
    print("[🔊] Transcribing audio...")
    transcription = transcribe_with_groq(
        GROQ_API_KEY=os.environ.get("GROQ_API_KEY"),
        audio_filepath=audio_filepath,
        stt_model="whisper-large-v3"
    )

    print("[🧠] Analyzing image with system prompt...")
    if image_filepath:
        response = analyze_image_with_query(
            query=system_prompt + transcription,
            encoded_image=encode_image(image_filepath),
            model="llama-3.2-11b-vision-preview"
        )
    else:
        response = "No image provided for me to analyze."

    print("[🎤] Generating speech from response...")
    output_audio_path = "final_response.mp3"
    text_to_speech_with_elevenlabs(input_text=response, output_filepath=output_audio_path)

    return transcription, response, output_audio_path

iface = gr.Interface(
    fn=process_inputs,
    inputs=[
        gr.Audio(sources=["microphone"], type="filepath", label="Speak to the Doctor"),
        gr.Image(type="filepath", label="Upload Image (e.g. X-ray, scan)")
    ],
    outputs=[
        gr.Textbox(label="Transcribed Text"),
        gr.Textbox(label="Doctor's Response"),
        gr.Audio(label="Doctor Speaks")
    ],
    title="Dr.MEDINTEL🧑‍⚕️",
    description="Speak your symptoms, upload an image, and hear the AI doctor respond!"
)

iface.launch(debug=True)

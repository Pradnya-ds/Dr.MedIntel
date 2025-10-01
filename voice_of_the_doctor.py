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
        f.write(b"".join(audio))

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

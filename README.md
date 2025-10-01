# 🩺 Dr.MedIntel – Voice-Enabled AI Doctor Assistant  

Dr.MedIntel is an **AI-powered voice-enabled doctor assistant** designed to provide quick medical insights, symptom analysis, and seamless doctor-patient interaction. It integrates **speech recognition, generative AI, and real-time audio processing** to deliver an intuitive healthcare experience.  

---

## 🚀 Features  
- 🎙️ **Voice Input (ASR):** Patients can speak symptoms/questions, and the assistant understands using **Whisper ASR**.  
- 🧠 **AI Reasoning Engine:** Uses **OpenAI GPT APIs** and trained medical datasets for generating human-like responses.  
- 🔊 **Voice Output (TTS):** Provides answers in natural speech using **ElevenLabs**.  
- 🌐 **Web Interface:** Built with **Gradio** for an interactive and user-friendly experience.  
- 🔄 **Modular Design:** Replaceable ASR, TTS, and AI models for flexibility.  
- 🏥 **Healthcare Focused:** Can assist doctors in patient triage, FAQs, and preliminary analysis.  

---

## 🛠️ Tech Stack  
- **Python** (core development language)  
- **FFmpeg + PortAudio** – Audio input/output handling  
- **Whisper (OpenAI)** – Automatic Speech Recognition (ASR)  
- **OpenAI GPT API** – Response generation  
- **ElevenLabs API** – Text-to-Speech (TTS)  
- **Gradio** – Lightweight web UI for doctors/patients  
- **Virtual Environments (Pipenv/venv/Conda)** – Dependency isolation  

---

## 📂 Project Structure  
Dr.MedIntel/
│── app.py # Main entry point
│── requirements.txt # Dependencies
│── modules/
│ ├── asr.py # Speech recognition (Whisper)
│ ├── brain.py # AI reasoning engine (OpenAI GPT)
│ ├── tts.py # Voice output (ElevenLabs)
│ ├── ui.py # Gradio web interface
│── assets/ # Audio/Image assets (if any)
│── README.md # Project documentation

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

import os
import time
import torch
import numpy as np

from transformers import VitsModel, AutoTokenizer
from scipy.io.wavfile import write

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create audio folder
os.makedirs("audio", exist_ok=True)

# Language model map
MODEL_MAP = {
    "en": "facebook/mms-tts-eng",
    "hi": "facebook/mms-tts-hin",
    "te": "facebook/mms-tts-tel",
    "ta": "facebook/mms-tts-tam",
    "kn": "facebook/mms-tts-kan",
}

# Cache loaded models
models = {}

# Load model
def load_model(lang):
    if lang not in models:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_MAP[lang])
        model = VitsModel.from_pretrained(MODEL_MAP[lang])

        models[lang] = (tokenizer, model)

    return models[lang]

# Speak API
@app.get("/speak")
def speak(
    text: str,
    lang: str = "en",
    tone: str = "normal"
):

    try:

        # Clean text
        text = text.strip()

        # Tone simulation
        if tone == "happy":
            text += "!"

        elif tone == "sad":
            text = "... " + text

        elif tone == "excited":
            text += "!!!"

        elif tone == "calm":
            text = text + "."

        # Ensure punctuation
        if not text.endswith((".", "!", "?")):
            text += "."

        # Load model
        tokenizer, model = load_model(lang)

        # Tokenize
        inputs = tokenizer(text, return_tensors="pt")

        # Generate speech
        with torch.no_grad():
            output = model(**inputs).waveform

        # Output file
        file_name = f"audio/{int(time.time())}.wav"

        # Convert waveform
        audio_data = output.squeeze().cpu().numpy()

        # Normalize
        if np.max(np.abs(audio_data)) != 0:
            audio_data = audio_data / np.max(np.abs(audio_data))

        # Convert to int16
        audio_data = (audio_data * 32767).astype(np.int16)

        # Save wav
        write(
            file_name,
            int(model.config.sampling_rate),
            audio_data
        )

        # Return audio
        return FileResponse(
            file_name,
            media_type="audio/wav"
        )

    except Exception as e:
        return {"error": str(e)}
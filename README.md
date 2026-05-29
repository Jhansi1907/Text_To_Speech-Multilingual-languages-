# 🎤 Multilingual Text-to-Speech System

## 📌 Project Overview

This project is a Multilingual Text-to-Speech (TTS) system developed using FastAPI, HTML, CSS, and JavaScript.

The application converts text into speech in multiple languages including:

- English
- Hindi
- Telugu
- Tamil
- Kannada

The system works offline after the initial model download.

---

# 🚀 Features

- Multilingual speech generation
- Offline support after first run
- Simple and user-friendly UI
- FastAPI backend
- Speech generation using MMS-TTS
- More natural English speech output
- Backend tone support (happy, sad, calm, excited)
- Audio generation in `.wav` format

---

# 🛠 Technologies Used

## Backend
- FastAPI
- Python

## Frontend
- HTML
- CSS
- JavaScript

## Machine Learning Models
- Facebook MMS-TTS
- XTTS v2 (Coqui TTS) exploration

## Libraries
- PyTorch
- Transformers
- NumPy
- SciPy


# 📌 Notes

- Internet is required only for the first model download
- After download, the system works offline
- English speech output is more natural and expressive
- Hindi, Telugu, Tamil, and Kannada outputs are understandable and functional
- Regional language outputs may still contain slight robotic or synthetic tone        variations depending on the pretrained multilingual model

---

# 📂 Project Structure

```plaintext
TEXT-TO-SPEECH/
│
├── Backend/
│   ├── main.py
│   ├── audio/
│
├── frontend/
│   └── index.html
│
├── README.md
├── requirements.txt
├── report.pdf
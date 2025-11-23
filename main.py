# File: backend/main.py

import openai
import os
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
import shutil

# --- Configuration ---
# Make sure you have your OpenAI API key set as an environment variable
# For example: export OPENAI_API_KEY='your_key_here'
openai.api_key = os.getenv("AIzaSyAS7dQ2A3dXtyoxQiyr64acoftpPDuwVBQ")

app = FastAPI()

# --- CORS Middleware ---
# This allows your React frontend (running on a different port)
# to communicate with this backend.
origins = [
    "http://localhost:3000", # Default React development port
    "http://localhost:5173", # Default Vite React development port
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- System Prompts for Different Modes ---
prompts = {
    "basic": "You are a friendly and encouraging English speaking coach. The user will provide you with a short audio recording of their speech. Your task is to correct any grammatical errors or mispronunciations and provide a corrected version of their sentences. Keep your feedback concise and clear.",
    "conversation": "You are an AI conversation partner. The user will start a conversation. Your role is to engage in the conversation naturally, ask follow-up questions, and gently correct any significant errors in their speech. Provide your response as if you were speaking back to them and include a short, separate feedback section on their language use.",
    "grammar": "You are a meticulous grammar and syntax expert for English learners. The user will provide a spoken sentence. Analyze it for grammatical errors, sentence structure, and word choice. Provide a detailed breakdown of the errors and explain how to correct them with examples.",
    "tone": "You are a communications expert specializing in tone and delivery. The user will provide a spoken sentence. Analyze the likely tone of their speech (e.g., confident, hesitant, friendly, assertive). Provide feedback on how they can adjust their tone to sound more [desired attribute, e.g., confident, professional] and suggest alternative phrasing if necessary."
}

@app.post("/analyze")
async def analyze_speech(audio_file: UploadFile = File(...), mode: str = Form("basic")):
    """
    This endpoint receives an audio file, transcribes it, and generates feedback.
    """
    print(f"Received audio file. Mode: {mode}")

    # 1. Save the uploaded audio file temporarily
    file_path = "temp_audio.webm"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(audio_file.file, buffer)

    # 2. Transcribe the audio using Whisper API
    try:
        with open(file_path, "rb") as audio:
            transcript_response = openai.audio.transcriptions.create(
                model="whisper-1",
                file=audio
            )
        transcribed_text = transcript_response.text
        print(f"Transcription: {transcribed_text}")
    except Exception as e:
        print(f"Error during transcription: {e}")
        return {"feedback": "Error: Could not transcribe the audio."}
    finally:
        # Clean up the temporary file
        if os.path.exists(file_path):
            os.remove(file_path)

    # 3. Generate feedback using the GPT model based on the selected mode
    try:
        system_prompt = prompts.get(mode, prompts["basic"])
        completion_response = openai.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Here is my spoken sentence: '{transcribed_text}'"}
            ]
        )
        feedback = completion_response.choices[0].message.content
        print(f"Feedback: {feedback}")
    except Exception as e:
        print(f"Error during feedback generation: {e}")
        return {"feedback": "Error: Could not generate feedback."}

    return {"feedback": feedback}

@app.get("/")
def read_root():
    return {"message": "Fluently AI Coach Backend is running."}
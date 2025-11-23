// Fluently-style AI English Coach - Starter Template (React + FastAPI)
// This includes a simple frontend with mic recording and a backend with GPT + Whisper pipeline

// ------------------------------
// 1. FRONTEND (React with Tailwind)
// ------------------------------
// File: frontend/src/App.jsx

import React, { useState } from 'react';

function App() {
const [recording, setRecording] = useState(false);
const [audioURL, setAudioURL] = useState(null);
const [feedback, setFeedback] = useState("");
const [mode, setMode] = useState("basic");

let mediaRecorder;
let audioChunks = [];

const startRecording = async () => {
const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
mediaRecorder = new MediaRecorder(stream);
mediaRecorder.start();
setRecording(true);
audioChunks = [];

Generated code
mediaRecorder.ondataavailable = (e) => {
  audioChunks.push(e.data);
};

mediaRecorder.onstop = async () => {
  const audioBlob = new Blob(audioChunks, { type: 'audio/webm' });
  setAudioURL(URL.createObjectURL(audioBlob));
  const formData = new FormData();
  formData.append("audio_file", audioBlob, "speech.webm");
  formData.append("mode", mode);

  const response = await fetch("http://localhost:8000/analyze", {
    method: "POST",
    body: formData
  });

  const data = await response.json();
  setFeedback(data.feedback);
};

setTimeout(() => {
  mediaRecorder.stop();
  setRecording(false);
}, 5000);


};

return (
<div className="min-h-screen flex flex-col items-center justify-center bg-gray-100 p-6">
<h1 className="text-2xl font-bold mb-4">🗣 Fluently AI Coach (Prototype)</h1>
<div className="mb-4">
<label className="mr-2 font-semibold">Mode:</label>
<select
value={mode}
onChange={(e) => setMode(e.target.value)}
className="px-2 py-1 border rounded"
>
<option value="basic">Basic Correction</option>
<option value="conversation">Conversation Coaching</option>
<option value="grammar">Grammar Focus</option>
<option value="tone">Tone Coaching</option>
</select>
</div>
<button onClick={startRecording} className="bg-blue-600 text-white px-4 py-2 rounded shadow">
{recording ? "Recording..." : "Start Speaking"}
</button>
{audioURL && <audio controls src={audioURL} className="mt-4" />}
{feedback && <p className="mt-4 text-lg whitespace-pre-line">📝 Feedback:
{feedback}</p>}
</div>
);
}

export default App;
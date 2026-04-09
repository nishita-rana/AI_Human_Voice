# 🧠 Empathy Engine: Human-Centric Speech Synthesis

**Empathy Engine** is a production-quality Python service designed to bridge the "uncanny valley" of standard Text-to-Speech (TTS). By combining state-of-the-art emotion detection with high-fidelity neural vocal modulation, it transforms static text into emotionally resonant, lifelike speech.

---

## 🚀 Key Features

*   **🎭 Deep Emotion Classification**: Utilizes the `distilroberta` transformer model to detect 7 nuanced emotional states (Joy, Sadness, Anger, Surprise, Fear, Disgust, and Neutral).
*   **🎙️ Neural Vocal Modulation**: Dynamically adjusts talking **Rate**, **Pitch**, and **Volume** using Microsoft Edge's Neural TTS engine (`edge-tts`).
*   **⚖️ Intensity-Aware Synthesis**: Scales vocal properties based on the confidence score of the emotion detection, ensuring "uniquely happy" sounds different from "extremely happy."
*   **🎨 Premium Glassmorphic Web UI**: A modern, responsive interface built with HTML5, Vanilla CSS, and FastAPI, featuring real-time waveform visualization and voice profile selection.
*   **💻 Robust CLI & API**: Fully accessible via command-line arguments and a RESTful FastAPI backend.

---

## 🏗️ System Architecture

```mermaid
graph TD
    A[User Input] --> B{Interface}
    B -->|CLI| C[argparse]
    B -->|Web| D[FastAPI Interface]
    C --> E[Emotion Engine]
    D --> E
    E -->|Transformers| F[Emotion + Intensity Vector]
    F --> G[SSML Mapping Logic]
    G -->|Prosody Parameters| H[Edge-TTS Engine]
    H --> I[Audio Output .mp3]
    I --> J[User Playback / Download]
```

---

## 🧠 Design Philosophy: Mapping Emotions to Voice

The core innovation of the Empathy Engine is the **Mapping Matrix**. We transform categorical emotions into continuous vocal parameters using SSML (Speech Synthesis Markup Language).

### 1. The Vocal Modulation Matrix

| Emotion | Rate (Speed) | Pitch (Height) | Volume (Loudness) | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **Joy** | ⬆️ +30% | ⬆️ +20% | ⬆️ +10% | High energy, bright, and fast-paced delivery. |
| **Sadness** | ⬇️ -40% | ⬇️ -20% | ⬇️ -30% | Low energy, somber, slower and softer tones. |
| **Anger** | ⬆️ +20% | ⬇️ -10% | ⬆️ +20% | Focused, forceful, and sharp delivery. |
| **Surprise** | ⬆️ +30% | ⬆️ +20% | ⬆️ +10% | Sudden breathiness and high-pitch peaks. |
| **Neutral** | ⏺️ 0% | ⏺️ 0% | ⏺️ 0% | Baseline conversational prosody. |

### 2. Implementation Logic
We use **Intensity Scaling** ($S$) to prevent robotic shifts. The final parameter is calculated as:
$Parameter_{final} = BaseModulation \times DetectionConfidence$

This ensures that subtle sentiments receive subtle vocal adjustments, while strong emotions receive maximum modulation.

---

## 🛠️ Setup & Installation

### Prerequisite
*   Python 3.8 or higher.
*   Active Internet Connection (required for Microsoft Neural Voices).

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/empathy-engine.git
cd empathy-engine
```

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r empathy_engine/requirements.txt
```

---

## 🏃 Running the Application

### Option 1: Web Interface (Recommended)
Launch the interactive web server:
```bash
python -m empathy_engine.app --web
```
Navigate to **`http://localhost:8000`** in your browser.

### Option 2: CLI Interface
Synthesize speech directly from the terminal:
```bash
python -m empathy_engine.app --text "The results are absolutely fantastic, I am so proud of the team!"
```

### Option 3: Integration Test
Run a full battery of emotional tests to verify the pipeline:
```bash
python empathy_engine/examples/test_empathy.py
```

---

## 📁 Project Structure

*   `empathy_engine/app.py`: Main entry point (FastAPI & CLI).
*   `empathy_engine/emotion.py`: Emotion detection pipeline using HuggingFace.
*   `empathy_engine/tts_engine.py`: Neural TTS wrapper and SSML generator.
*   `empathy_engine/mapping.py`: Logic for mapping emotions to vocal parameters.
*   `empathy_engine/static/`: Web UI assets (HTML, CSS, JS).
*   `empathy_engine/examples/`: Integration test scripts.

---

Built with ❤️ for the **AI Assignment**.

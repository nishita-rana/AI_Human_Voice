# 🧠 Empathy Engine

**Empathy Engine** is a production-quality Python service that converts text into emotionally expressive speech. It bridges the gap between static text and human-like vocal delivery by dynamically modulating **Rate, Pitch, and Volume** based on detected sentiment.

---

## 🚀 Features

*   **Neural Emotion Synthesis**: Uses `edge-tts` (Microsoft Neural voices) to deliver human-like prosody, moving out of the "uncanny valley."
*   **Deep Emotion Detection**: Uses `j-hartmann/emotion-english-distilroberta-base` to classify text into 7 nuanced emotional states.
*   **Vocal Parameter Modulation**: 
    *   **Rate**: Adjusts talking speed based on energy.
    *   **Pitch**: Shifts tonal height to convey mood (e.g., higher for joy, lower for sadness).
    *   **Volume**: Modulates loudness for emphasis.
*   **Intensity Scaling**: Natural language scaling (e.g., "I'm okay" vs "I'm AMAZED!") scales the vocal effect.
*   **Premium Web UI**: A glassmorphic interface with real-time waveform visualization and download capabilities.

---

## 🏗️ Architecture

```mermaid
graph TD
    A[User Input] --> B{Interface}
    B -->|CLI| C[argparse]
    B -->|Web| D[FastAPI]
    C --> E[Emotion Detector]
    D --> E
    E -->|Transformers| F[Emotion + Intensity Score]
    F --> G[Mapping Logic]
    G -->|SSML Parameters| H[Edge-TTS Engine]
    H --> I[Audio Output .mp3]
    I --> J[User Playback / Download]
```

---

## 🧠 Design Decisions & Logic Mapping

The core challenge of the Empathy Engine is the **Mapping Logic** (implemented in `mapping.py`). We use a percentage-based modulation system to ensure compatibility across different neural voices.

### 1. The Emotion-to-Voice Matrix

| Emotion | Rate | Pitch | Vol | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **Joy** | ⬆️ +30% | ⬆️ +20% | ⬆️ +10% | High energy, bright, and fast talking. |
| **Sadness** | ⬇️ -40% | ⬇️ -20% | ⬇️ -30% | Low energy, somber, slower and softer. |
| **Anger** | ⬆️ +20% | ⬇️ -10% | ⬆️ +20% | Focused, forceful, and sharp delivery. |
| **Surprise** | ⬆️ +30% | ⬆️ +20% | ⬆️ +10% | Sudden breathiness and high-pitch peak. |
| **Neutral** | ⏺️ 0% | ⏺️ 0% | ⏺️ 0% | Baseline conversational prosody. |

### 2. Intensity Scaling Mathematics
We don't just apply a static shift. The engine uses the model's confidence score ($S \in [0, 1]$) as a multiplier:
$Parameter_{final} = BaseShift \times Score_{intensity}$

This ensures that "I am happy" (0.6 intensity) sounds subtle, while "I am SO HAPPY!" (0.99 intensity) has maximum vocal affect.

---

## 🛠️ Setup Instructions

### 1. Requirements
*   Python 3.8+
*   Active Internet Connection (for Neural TTS)

### 2. Installation
```bash
pip install -r requirements.txt
pip install edge-tts
```

---

## 🏃 How to Run

### Web Interface
```bash
python -m empathy_engine.app --web
```
Navigate to: **`http://localhost:8000`**

### CLI Interface
```bash
python -m empathy_engine.app --text "The team did an incredible job today!"
```

---

Built with ❤️ by the **Empathy Engine Team**

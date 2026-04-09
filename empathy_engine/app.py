import argparse
import uvicorn
import os
import sys
import asyncio
import edge_tts
from typing import Optional, List
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
try:
    from .emotion import EmotionDetector
    from .tts_engine import TTSEngine
    from .utils import logger
except (ImportError, ValueError):
    from emotion import EmotionDetector
    from tts_engine import TTSEngine
    from utils import logger

# Initialize Components
detector = EmotionDetector()
engine = TTSEngine()

app = FastAPI(title="Empathy Engine API")

# Mount static files for the web interface
base_dir = os.path.dirname(os.path.abspath(__file__))
static_dir = os.path.join(base_dir, "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

class TextRequest(BaseModel):
    text: str
    voice_id: Optional[str] = None

@app.get("/voices")
async def get_voices():
    try:
        voices = await edge_tts.VoicesManager.create()
        # Filter for English voices only for better UX
        en_voices = voices.find(Language="en")
        return [{"id": v["ShortName"], "name": f"{v['FriendlyName']} ({v['Gender']})"} for v in en_voices]
    except Exception as e:
        logger.error(f"Failed to fetch edge-tts voices: {e}")
        return []

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse(os.path.join(static_dir, "favicon.png"))

@app.get("/")
async def read_index():
    return FileResponse(os.path.join(static_dir, "index.html"))

@app.post("/synthesize")
async def synthesize(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        # 1. Detect Emotion
        emotion_data = detector.detect_emotion(request.text)
        
        # 2. Generate Speech (Async)
        audio_path = await engine.generate_speech(request.text, emotion_data, voice_id=request.voice_id)
        
        # 3. Return response with relative path for web access
        relative_path = f"/static/outputs/{os.path.basename(audio_path)}"
        
        return {
            "text": request.text,
            "emotion": emotion_data['dominant_emotion'],
            "intensity": emotion_data['intensity'],
            "audio_url": relative_path,
            "all_scores": emotion_data['all_scores']
        }
    except Exception as e:
        logger.error(f"Synthesis failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def run_cli_async(text: str):
    logger.info(f"Running CLI synthesis for: {text}")
    try:
        emotion_data = detector.detect_emotion(text)
        audio_path = await engine.generate_speech(text, emotion_data)
        print("\n" + "="*50)
        print("EMPATHY ENGINE OUTPUT")
        print("="*50)
        print(f"Input Text: {text}")
        print(f"Detected Emotion: {emotion_data['dominant_emotion'].upper()} (Intensity: {emotion_data['intensity']:.2f})")
        print(f"Audio File Saved At: {audio_path}")
        print("="*50 + "\n")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Empathy Engine: Text to Emotionally Expressive Speech")
    parser.add_argument("--text", type=str, help="Text to convert to speech")
    parser.add_argument("--web", action="store_true", help="Run the web interface server")
    parser.add_argument("--port", type=int, default=8000, help="Port for the web server")
    
    args = parser.parse_args()
    
    if args.web:
        logger.info(f"Starting web server on port {args.port}...")
        print(f"\n" + "="*50)
        print(f"STARTING EMPATHY ENGINE WEB UI")
        print(f"URL: http://localhost:{args.port}")
        print("="*50 + "\n")
        uvicorn.run(app, host="0.0.0.0", port=args.port)

    elif args.text:
        asyncio.run(run_cli_async(args.text))
    else:
        parser.print_help()

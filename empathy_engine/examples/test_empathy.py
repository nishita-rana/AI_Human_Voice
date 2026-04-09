import asyncio
import os
import sys

# Add the root directory to sys.path to allow importing the package
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from empathy_engine.emotion import EmotionDetector
from empathy_engine.tts_engine import TTSEngine

async def main():
    print("--- Empathy Engine Integration Test ---")
    
    # 1. Initialize Components
    detector = EmotionDetector()
    engine = TTSEngine()
    
    test_cases = [
        ("I am so incredibly happy that this worked out!", "joy"),
        ("It is a dark, cold, and lonely night.", "sadness"),
        ("I am absolutely furious about the delay!", "anger"),
        ("Wow! I can't believe we actually did it!", "surprise")
    ]
    
    for text, expected_emotion in test_cases:
        print(f"\n[Testing]: \"{text}\"")
        
        # 2. Detect Emotion
        res = detector.detect_emotion(text)
        print(f"Detected: {res['dominant_emotion'].upper()} (Intensity: {res['intensity']:.2f})")
        
        # 3. Generate Speech
        audio_path = await engine.generate_speech(text, res)
        print(f"Audio Generated: {os.path.basename(audio_path)}")
        
    print("\n--- Test Complete ---")

if __name__ == "__main__":
    asyncio.run(main())

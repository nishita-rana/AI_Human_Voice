from transformers import pipeline
try:
    from .utils import logger
except (ImportError, ValueError):
    from utils import logger
import torch

class EmotionDetector:
    def __init__(self):
        logger.info("Initializing EmotionDetector model...")
        device = 0 if torch.cuda.is_available() else -1
        
        models = [
            "j-hartmann/emotion-english-distilroberta-base",
            "michellejieli/emotion_text_classifier"
        ]
        
        self.classifier = None
        for model_name in models:
            try:
                logger.info(f"Attempting to load model: {model_name}...")
                self.classifier = pipeline(
                    "text-classification", 
                    model=model_name, 
                    top_k=None, 
                    device=device,
                    revision="main"
                )
                logger.info(f"EmotionDetector successfully loaded: {model_name}")
                break
            except Exception as e:
                logger.error(f"Failed to load model {model_name}: {e}")
        
        if self.classifier is None:
            logger.error("CRITICAL: All emotion models failed to load. Running in Fallback Mode (Neutral).")

            
    def detect_emotion(self, text: str) -> dict:
        if self.classifier is None:
            logger.warning("Classifier is None. Using fallback emotion.")
            return {"dominant_emotion": "neutral", "intensity": 0.5, "all_scores": {}}

        logger.info(f"Analyzing text: '{text[:50]}...'")
        output = self.classifier(text)[0]
        # output is a list of dicts: [{'label': 'joy', 'score': 0.99}, ...]
        all_scores = { item['label']: item['score'] for item in output }
        dominant_emotion = max(output, key=lambda x: x['score'])
        
        result = {
            "dominant_emotion": dominant_emotion['label'],
            "intensity": dominant_emotion['score'],
            "all_scores": all_scores
        }
        logger.info(f"Detected emotion: {result['dominant_emotion']} with intensity {result['intensity']:.2f}")
        return result

import os
import time
import asyncio
import edge_tts
try:
    from .utils import get_output_dir, logger
    from .mapping import get_voice_parameters
except (ImportError, ValueError):
    from utils import get_output_dir, logger
    from mapping import get_voice_parameters

class TTSEngine:
    def __init__(self):
        self.output_dir = get_output_dir()
        # Default high-quality neural voice
        self.default_voice = "en-US-AriaNeural"

    async def generate_speech(self, text: str, emotion_data: dict, voice_id: str = None) -> str:
        """
        Generates expressive speech using Edge-TTS and SSML for modulation.
        """
        logger.info(f"Generating high-fidelity speech...")
        params = get_voice_parameters(emotion_data)
        
        # Select voice
        voice = voice_id if voice_id else self.default_voice
        
        # Prepare SSML
        # Edge-TTS supports prosody: pitch, rate, volume
        ssml = f"""
        <speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='en-US'>
            <voice name='{voice}'>
                <prosody pitch='{params["pitch"]}' rate='{params["rate"]}' volume='{params["volume"]}'>
                    {text}
                </prosody>
            </voice>
        </speak>
        """
        
        timestamp = int(time.time() * 1000)
        filename = f"speech_{timestamp}.mp3"
        output_path = os.path.join(self.output_dir, filename)
        
        logger.info(f"Applying SSML Parameters -> Rate: {params['rate']}, Volume: {params['volume']}, Pitch: {params['pitch']}")
        
        try:
            communicate = edge_tts.Communicate(text, voice, rate=params['rate'], volume=params['volume'], pitch=params['pitch'])
            await communicate.save(output_path)
            
            if os.path.exists(output_path):
                logger.info(f"Speech saved successfully to {output_path}")
                return output_path
            else:
                raise RuntimeError("File was not created by edge-tts.")
        except Exception as e:
            logger.error(f"Edge-TTS generation failed: {e}")
            raise e

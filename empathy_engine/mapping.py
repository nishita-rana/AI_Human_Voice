def get_voice_parameters(emotion_data: dict) -> dict:
    """
    Map emotion and its intensity to speech target parameters.
    Targets for Neural Voices (percentages):
    - rate: Default 0% (range -50% to +50%)
    - volume: Default 0% (range -50% to +50%)
    - pitch: Default 0% (range -50% to +50%)
    """
    dominant = emotion_data.get("dominant_emotion", "neutral").lower()
    intensity = emotion_data.get("intensity", 0.5)
    
    rate = 0
    volume = 0
    pitch = 0
    
    if dominant in ['joy', 'surprise']:
        rate = int(30 * intensity)
        pitch = int(20 * intensity)
        volume = 10
    elif dominant == 'anger':
        rate = int(20 * intensity)
        pitch = int(-10 * intensity)
        volume = 20
    elif dominant in ['sadness', 'fear', 'disgust']:

        rate = int(-40 * intensity)
        pitch = int(-20 * intensity)
        volume = int(-30 * intensity)
        
    # Edge-TTS is most stable with Hz for pitch and % for rate/volume
    return {
        "rate": f"{rate:+d}%",
        "volume": f"{volume:+d}%",
        "pitch": f"{pitch:+d}Hz"
    }

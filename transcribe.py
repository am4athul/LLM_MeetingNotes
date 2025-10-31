from faster_whisper import WhisperModel

def transcribe_audio(file_path):
    try:
        # Load whisper model (use "base", "small", or "medium" depending on your system)
        model = WhisperModel("small", device="cpu", compute_type="int8")
        segments, info = model.transcribe(file_path, beam_size=5)
        
        full_text = ""
        for segment in segments:
            full_text += segment.text + " "
        return full_text.strip()
    except Exception as e:
        return f"❌ Error during transcription: {str(e)}"

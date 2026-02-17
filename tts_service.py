from gtts import gTTS
import os
import uuid


def generate_tts(text: str):

    filename = f"audio_{uuid.uuid4()}.mp3"
    filepath = os.path.join("audios", filename)

    os.makedirs("audios", exist_ok=True)

    tts = gTTS(text=text)
    tts.save(filepath)

    file_size = os.path.getsize(filepath)

    return filename, file_size


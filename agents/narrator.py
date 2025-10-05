# agents/narrator.py

import os
from gtts import gTTS

def create_narration(module_title, text_content, output_folder):
    """
    Converts text into an MP3 audio file using Google Text-to-Speech.
    """
    print(f"LOG: Generating narration for: {module_title}")

    # --- Create TTS Object ---
    tts = gTTS(text=text_content, lang='en', slow=False)

    # --- Save Audio File ---
    safe_title = "".join(c for c in module_title if c.isalnum() or c in (' ', '_')).rstrip()
    file_path = os.path.join(output_folder, f"{safe_title.replace(' ', '_')}.mp3")
    tts.save(file_path)

    return file_path


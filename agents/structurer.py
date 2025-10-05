# agents/structurer.py

def structure_content(raw_text):
    """
    Splits the raw text into separate modules.
    This function treats each paragraph as a new module.
    """
    print("LOG: Structuring content...")
    # Split by double newlines (which separate paragraphs) and remove any empty lines.
    modules = [paragraph.strip() for paragraph in raw_text.split('\n\n') if paragraph.strip()]
    return modules


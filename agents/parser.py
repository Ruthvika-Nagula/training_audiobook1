# agents/parser.py

def parse_document(uploaded_file):
    """
    Reads the content from the uploaded text file.
    """
    print("LOG: Parsing document...")
    # The file is uploaded as bytes, so we decode it into a standard string.
    return uploaded_file.getvalue().decode("utf-8")


import streamlit as st
import os
import shutil

# Import the agent functions from their respective files
from agents.parser import parse_document
from agents.structurer import structure_content
from agents.visualizer import create_slide
from agents.narrator import create_narration

# --- Page Configuration ---
st.set_page_config(
    page_title="Corporate Training Audiobook Generator",
    page_icon="🎙️",
    layout="wide"
)

st.title("🎙️ AI Corporate Training Audiobook Generator")
st.markdown("Upload your company's policy documents or training manuals (.txt) to generate an audio-visual training experience.")

# --- Output Directory Setup ---
# Create a directory to store the generated files
OUTPUT_DIR = "output"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# --- File Uploader ---
uploaded_file = st.file_uploader(
    "Choose a .txt file",
    type="txt",
    help="Please upload a plain text file."
)

if uploaded_file is not None:
    # --- Generate Button ---
    if st.button("Generate Training Material", type="primary"):
        # Clean up previous output before generating new content
        if os.path.exists(OUTPUT_DIR):
            shutil.rmtree(OUTPUT_DIR)
        os.makedirs(OUTPUT_DIR)

        with st.spinner("Generating your training modules... This may take a moment."):
            # --- Agent Workflow ---
            # 1. Document Parser Agent
            raw_text = parse_document(uploaded_file)
            st.write("✅ Document parsed successfully.")

            # 2. Content Structuring Agent
            modules = structure_content(raw_text)
            st.write(f"✅ Content structured into {len(modules)} modules.")

            # 3. & 4. Visualizer and Voice Coach Agents (Loop through each module)
            for i, module_text in enumerate(modules):
                module_title = f"Module {i+1}"
                
                # --- Display in Streamlit App ---
                st.subheader(module_title)
                st.write(module_text)
                
                col1, col2 = st.columns(2)

                with col1:
                    # Generate the visual slide
                    image_path = create_slide(module_title, module_text, OUTPUT_DIR)
                    st.image(image_path, caption="Generated Visual Slide")

                with col2:
                    # Generate the narration
                    audio_path = create_narration(module_title, module_text, OUTPUT_DIR)
                    st.audio(audio_path, format="audio/mp3", start_time=0)
                    st.markdown(f"[Download Audio]({audio_path})") # This won't work locally but is useful for deployed apps

            st.success("🎉 Your audio-visual training material has been generated successfully!")

import streamlit as st
from deep_translator import MyMemoryTranslator, GoogleTranslator
from edge_tts import Communicate
import asyncio
import os

st.set_page_config(page_title="Language Translator AI", page_icon=":)", layout="centered")

st.title("AI Multi Language Voice Translator")
st.write("A clean, interactive translation engine featuring neural voice synthesis made/coded by fasih.")
st.markdown("---")

VOICES = {
    "English": "en-US-BrianNeural",
    "Spanish": "es-ES-AlvaroNeural",
    "French": "fr-FR-HenriNeural",
    "German": "de-DE-KillianNeural",
    "Italian": "it-IT-DiegoNeural",
    "Urdu": "ur-PK-AsadNeural",
    "Arabic": "ar-AE-HamdanNeural",
    "Hindi": "hi-IN-MadhurNeural"
}
options = list(VOICES.keys())

if "src_lang" not in st.session_state:
    st.session_state.src_lang = "English"
if "tgt_lang" not in st.session_state:
    st.session_state.tgt_lang = "Spanish"

col1, col2, col3 = st.columns([4, 1, 4])

with col1:
    src_lang = st.selectbox("From:", options, index=options.index(st.session_state.src_lang))
    st.session_state.src_lang = src_lang

with col2:
    st.markdown("<p style='text-align: center; margin-top: 28px;'>🔄</p>", unsafe_allow_html=True)
    if st.button("Swap", help="Click to exchange selections"):
        old_src = st.session_state.src_lang
        st.session_state.src_lang = st.session_state.tgt_lang
        st.session_state.tgt_lang = old_src
        st.rerun()

with col3:
    target_lang = st.selectbox("To:", options, index=options.index(st.session_state.tgt_lang))
    st.session_state.tgt_lang = target_lang

text_input = st.text_area("Input Content:", placeholder="Type your text or phrases here...", height=140)

char_count = len(text_input)
max_chars = 1000
if char_count > 0:
    st.markdown(f"<p style='text-align: right; color: gray; font-size: 0.8rem;'>Characters: {char_count}/{max_chars}</p>", unsafe_allow_html=True)

async def run_tts_generation(text, voice, path):
    """Asynchronous core helper targeting the Microsoft speech pipeline"""
    communicator = Communicate(text, voice)
    await communicator.save(path)

if st.button("Translate & Synthesize Audio", type="primary"):
    if not text_input.strip():
        st.warning("Please input valid text content to run translation operations.")
    elif char_count > max_chars:
        st.error(f"Text entry exceeds safety thresholds. Please limit inputs to {max_chars} characters.")
    else:
        with st.spinner("Processing regional translations and compiling voice audio layers..."):
            try:
                try:
                    translated = MyMemoryTranslator(
                        source=src_lang.lower(), 
                        target=target_lang.lower()
                    ).translate(text_input)
                except Exception:
                    translated = GoogleTranslator(source='auto', target=target_lang.lower()).translate(text_input)

                st.success("### Translated Output:")
                st.info(translated)

                temp_audio_file = "voice_stream.mp3"
                voice_profile = VOICES.get(target_lang, "en-US-BrianNeural")

                asyncio.run(run_tts_generation(translated, voice_profile, temp_audio_file))

                st.write(" **Neural Vocal Stream:**")
                st.audio(temp_audio_file, format="audio/mp3")

                if os.path.exists(temp_audio_file):
                    os.remove(temp_audio_file)
                
            except Exception as system_error:
                st.error(f"Processing error during core execution sequences: {system_error}")

st.markdown("---")
st.caption("Developed by Muhammad Fasih")
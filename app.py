import streamlit as st
from transcribe import transcribe_audio
from summarize import generate_meeting_summary

st.set_page_config(page_title="Meeting Notes & Action Item Extractor", layout="wide")
st.title("🧾 Meeting Notes & Action Item Extractor (Offline - FasterWhisper + Ollama)")

uploaded_file = st.file_uploader("🎙️ Upload meeting audio (.mp3 / .wav)", type=["mp3", "wav"])

if uploaded_file is not None:
    temp_path = "temp_audio.mp3"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    with st.spinner("🎧 Transcribing audio locally..."):
        transcript = transcribe_audio(temp_path)

    st.subheader("🗒️ Transcript")
    st.write(transcript)

    with st.spinner("🧠 Generating structured notes and action items..."):
        output = generate_meeting_summary(transcript)

    st.subheader("✅ Meeting Notes & Action Items")
    st.markdown(output)

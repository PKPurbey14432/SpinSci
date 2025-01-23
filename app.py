import streamlit as st
from tempfile import NamedTemporaryFile
from cloud_transcribe import transcribe_audio_cloud
from local_transcribe import transcribe_audio_local, create_encounter_note, create_evulation_form
import os


def main():
    st.title("Audio Transcription and Encounter Form Generator")

    audio_file = st.file_uploader("Upload an audio file", type=["mp3", "wav", "ogg","mp4","mkv"])

    transcribe_option = st.radio("Select transcription method:", ("Local Transcribe", "Cloud Transcribe"))

    if audio_file is not None:
        # Save the uploaded file temporarily
        with NamedTemporaryFile(delete=False, suffix=audio_file.name) as temp_audio:
            temp_audio.write(audio_file.read())
            temp_path = temp_audio.name

        st.audio(audio_file, format="audio/wav", start_time=0)
        if st.button("Transcribe Audio"):
            if transcribe_option == "Local Transcribe":
                transcription = transcribe_audio_local(temp_path)
            else:
                transcription = transcribe_audio_cloud(temp_path)

            os.remove(temp_path) 

            # Display transcription
            st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)
            st.subheader("Transcribed Text")
            st.write(transcription)
            st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)

            # Generate Encounter Form
            st.subheader("Encounter Form")
            encounter_note = create_encounter_note(transcription)
            st.write(encounter_note)
            st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)

            st.subheader("Evaluation Form")
            eval_form = create_evulation_form(transcription)
            st.write(eval_form)

if __name__ == "__main__":
    main()

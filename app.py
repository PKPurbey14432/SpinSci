import streamlit as st
from tempfile import NamedTemporaryFile
from cloud_transcribe import transcribe_audio_cloud
from local_transcribe import transcribe_audio_local, create_encounter_note, create_evulation_form, create_soap_note, push_encountet_to_emr
from insurance_extraction import main_demo, generate_the_icd_cpt_codes
from wound_analysis import wound_detection_page, wound_dimension_page
from push_note_to_emr import create_payload
import os
import json


def transcribe():
    st.title("Audio Transcription and Encounter Form Generator")

    audio_file = st.file_uploader("Upload an audio file", type=["mp3", "wav", "ogg","mp4","mkv","m4a"])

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



# Load saved cards from a file (simulated)
def load_saved_cards():
    try:
        with open("saved_cards.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

# Save card details to a file
def save_card(card_details):
    saved_cards = load_saved_cards()
    saved_cards.append(card_details)
    with open("saved_cards.json", "w") as file:
        json.dump(saved_cards, file)

# Update card details
def update_card(old_card_number, new_card_details):
    saved_cards = load_saved_cards()
    for i, card in enumerate(saved_cards):
        if card['card_number'] == old_card_number:
            saved_cards[i] = new_card_details
            break
    with open("saved_cards.json", "w") as file:
        json.dump(saved_cards, file)

# Delete card from the saved list
def delete_card(card_number):
    saved_cards = load_saved_cards()
    saved_cards = [card for card in saved_cards if card['card_number'] != card_number]
    with open("saved_cards.json", "w") as file:
        json.dump(saved_cards, file)

# Reset session state function
def reset_payment():
    st.session_state["show_manual_entry"] = False
    st.session_state["show_manual_save"] = False
    st.session_state["payment_selection"] = None
    st.session_state["payment_success"] = False

# Initialize session state variables
if "show_manual_entry" not in st.session_state:
    st.session_state["show_manual_entry"] = False
if "show_manual_save" not in st.session_state:
    st.session_state["show_manual_save"] = False
if "payment_selection" not in st.session_state:
    st.session_state["payment_selection"] = None
if "payment_success" not in st.session_state:
    st.session_state["payment_success"] = False

# def payment_ui():
#     # UI Header
#     st.title("Payment")

#     # Simulated bot interaction
#     st.subheader("Payment Selection")
#     user_choice = st.radio("Would you like to do full payment or partial payment?", ["Full Payment", "Partial Payment"], index=None)
#     if user_choice:
#         st.session_state["payment_selection"] = user_choice
#         st.success(f"You selected {user_choice}.")

#     # Show payment UI only after user selection
#     if st.session_state["payment_selection"] and not st.session_state["payment_success"]:
#         # Use a Saved Card
#         st.subheader("Use a Saved Card")
#         with st.container(border=True):
#             saved_cards = load_saved_cards()
#             if saved_cards:
#                 for card in saved_cards:
#                     col1, col2, col3 = st.columns([4, 1, 1])  # 3 columns for card info and buttons
#                     with col1:
#                         st.markdown(f"**Visa x{card['card_number'][-4:]}**<br> *Expires {card['expiry']}*", unsafe_allow_html=True)
#                     with col2:
#                         if st.button("Process", key=f"process_{card['card_number']}"):
#                             st.success("Payment Processed Successfully!")
#                             st.session_state["payment_success"] = True
#                     with col3:
#                         edit_button = st.button("Edit", key=f"edit_{card['card_number']}")
#                         delete_button = st.button("Delete", key=f"delete_{card['card_number']}")
                        
#                         # Handle edit button
#                         if edit_button:
#                             new_card_number = st.text_input("Edit Card Number", value=card['card_number'], key=f"edit_number_{card['card_number']}")
#                             new_expiry = st.text_input("Edit Expiry Date (MM/YY)", value=card['expiry'], key=f"edit_expiry_{card['card_number']}")
#                             if st.button("Update Card", key=f"update_{card['card_number']}"):
#                                 updated_card = {"card_number": new_card_number, "expiry": new_expiry}
#                                 update_card(card['card_number'], updated_card)
#                                 st.success("Card Updated Successfully!")
#                                 reset_payment()
                        
#                         # Handle delete button
#                         if delete_button:
#                             delete_card(card['card_number'])
#                             st.success("Card Deleted Successfully!")
#                             reset_payment()
#             else:
#                 st.markdown("*No saved cards.*")
        
#         # Use a New Card
#         st.subheader("Use a New Card")
#         with st.container(border=True):
#             col1, col2 = st.columns(2)
#             with col1:
#                 if st.button("Swipe/Manual"):
#                     st.session_state["show_manual_entry"] = True
#             with col2:
#                 if st.button("Swipe/Manual and Save"):
#                     st.session_state["show_manual_save"] = True

#         # Popover for Manual Entry
#         if st.session_state["show_manual_entry"]:
#             with st.popover("Enter Card Details"):
#                 card_number = st.text_input("Card Number", max_chars=16, key="manual_card")
#                 expiry = st.text_input("Expiry Date (MM/YY)", key="manual_expiry")
#                 cvv = st.text_input("CVV", max_chars=3, type="password", key="manual_cvv")
#                 if st.button("Process Payment"):
#                     if card_number and expiry and cvv:
#                         st.success("Payment Successful!")
#                         reset_payment()
#                     else:
#                         st.error("Please enter all details correctly.")

#         # Popover for Manual Entry & Save
#         if st.session_state["show_manual_save"]:
#             with st.popover("Enter & Save Card Details"):
#                 card_number = st.text_input("Card Number", max_chars=16, key="save_card")
#                 expiry = st.text_input("Expiry Date (MM/YY)", key="save_expiry")
#                 cvv = st.text_input("CVV", max_chars=3, type="password", key="save_cvv")
#                 if st.button("Save & Process Payment"):
#                     if card_number and expiry and cvv:
#                         save_card({"card_number": card_number, "expiry": expiry})
#                         st.success("Card Saved & Payment Successful!")
#                         reset_payment()
#                     else:
#                         st.error("Please enter all details correctly.")

#     # If payment is successful, allow resetting the form
#     if st.session_state["payment_success"]:
#         st.success("Payment Completed Successfully!")
#         if st.button("Make Another Payment"):
#             reset_payment()


# def transcribe_and_generate_soap():
#     st.title("Audio Transcription and Push Encounter to EMR")
#     if "transcription" not in st.session_state:
#         st.session_state.transcription = ""
#     if "soap_notes" not in st.session_state:
#         st.session_state.soap_notes = ""

#     audio_file = st.file_uploader("Upload an audio file", type=["mp3", "wav", "ogg","mp4","mkv","m4a"])

#     transcribe_option = st.radio("Select transcription method:", ("Local Transcribe", "Cloud Transcribe"))

#     if audio_file is not None:
#         # Save the uploaded file temporarily
#         with NamedTemporaryFile(delete=False, suffix=audio_file.name) as temp_audio:
#             temp_audio.write(audio_file.read())
#             temp_path = temp_audio.name

#         st.audio(audio_file, format="audio/wav", start_time=0)
#         if st.button("Transcribe Audio"):
#             if transcribe_option == "Local Transcribe":
#                 st.session_state.transcription = transcribe_audio_local(temp_path)
#             else:
#                 st.session_state.transcription = transcribe_audio_cloud(temp_path)

#             os.remove(temp_path) 

#             # Display transcription
#             st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)
#             st.subheader("Transcribed Text")
#             st.write(st.session_state.transcription)
#             st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)

#             # Generate Encounter Form
#             st.subheader("SOAP NOTE")
#             st.session_state.soap_notes = create_soap_note(st.session_state.transcription)
#             st.write(st.session_state.soap_notes)
#             st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)
#             patient_id = st.text_input("Enter Patient ID:")
            
#             if st.button("Submit SOAP Note to EMR"):
#                 if patient_id:
#                     response = create_payload(patient_id, st.session_state.soap_notes)
#                     st.success(response)
#                 else:
#                     st.error("Please enter a valid Patient ID.")


def transcribe_and_generate_soap():
    st.title("Audio Transcription and Push Encounter to EMR")

    if "transcription" not in st.session_state:
        st.session_state.transcription = ""
    if "soap_notes" not in st.session_state:
        st.session_state.soap_notes = ""

    audio_file = st.file_uploader("Upload an audio file", type=["mp3", "wav", "ogg", "mp4", "mkv", "m4a"])

    transcribe_option = st.radio("Select transcription method:", ("Local Transcribe", "Cloud Transcribe"))
    
    if audio_file is not None:
        with NamedTemporaryFile(delete=False, suffix=audio_file.name) as temp_audio:
            temp_audio.write(audio_file.read())
            temp_path = temp_audio.name

        st.audio(audio_file, format="audio/wav", start_time=0)
        
        if st.button("Transcribe Audio"):
            if transcribe_option == "Local Transcribe":
                st.session_state.transcription = transcribe_audio_local(temp_path)
            else:
                st.session_state.transcription = transcribe_audio_cloud(temp_path)
            
            os.remove(temp_path) 

            st.session_state.soap_notes = create_soap_note(st.session_state.transcription)
    
    if st.session_state.transcription:
        st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)
        st.subheader("Transcribed Text")
        st.write(st.session_state.transcription)
        st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)

    if st.session_state.soap_notes:
        st.subheader("SOAP NOTE")
        st.write(st.session_state.soap_notes)
        st.markdown("<hr style='border:2px solid #FF6347;'>", unsafe_allow_html=True)

        patient_id = st.text_input("Enter Patient ID:")
        
        if st.button("Push SOAP Note to EMR"):
            if patient_id:
                response = create_payload(patient_id, st.session_state.soap_notes)
                if response == 201:
                    st.success("SOAP Note submitted successfully!")
                else:
                    st.error("Failed to submit SOAP Note. Please try again.")
            else:
                st.error("Please enter a valid Patient ID.")

def payment_ui():
    # UI Header
    st.title("Payment")

    # Simulated bot interaction
    st.subheader("Payment Selection")
    user_choice = st.radio("Would you like to do full payment or partial payment?", ["Full Payment", "Partial Payment"], index=None)

    if user_choice:
        st.session_state["payment_selection"] = user_choice
        st.success(f"You selected {user_choice}.")

    # Show credit card details only if "Full Payment" is selected
    if st.session_state.get("payment_selection") == "Full Payment":
        st.subheader("Use a Saved Card")
        with st.container(border=True):
            saved_cards = load_saved_cards()
            if saved_cards:
                for card in saved_cards:
                    col1, col2, col3 = st.columns([4, 1, 1])  # 3 columns for card info and buttons
                    with col1:
                        st.markdown(f"**Visa x{card['card_number'][-4:]}**<br> *Expires {card['expiry']}*", unsafe_allow_html=True)
                    with col2:
                        if st.button("Process", key=f"process_{card['card_number']}"):
                            st.success("Payment in Processed!")  # Updated message
                            st.session_state["payment_success"] = True
                    with col3:
                        if st.button("Edit", key=f"edit_{card['card_number']}"):
                            update_card(card)
                        if st.button("Delete", key=f"delete_{card['card_number']}"):
                            delete_card(card['card_number'])
                            st.success("Card Deleted Successfully!")
                            reset_payment()
            else:
                st.markdown("*No saved cards.*")

        # Use a New Card
        st.subheader("Use a New Card")
        with st.container(border=True):
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Swipe/Manual"):
                    st.session_state["show_manual_entry"] = True
            with col2:
                if st.button("Swipe/Manual and Save"):
                    st.session_state["show_manual_save"] = True

        # Popover for Manual Entry
        if st.session_state.get("show_manual_entry"):
            with st.popover("Enter Card Details"):
                card_number = st.text_input("Card Number", max_chars=16, key="manual_card")
                expiry = st.text_input("Expiry Date (MM/YY)", max_chars=5,key="manual_expiry")
                cvv = st.text_input("CVV", max_chars=3, type="password", key="manual_cvv")
                if st.button("Process Payment"):
                    if card_number and expiry and cvv:
                        st.success("Payment in Processed!")  # Updated message
                        reset_payment()
                    else:
                        st.error("Please enter all details correctly.")

        # Popover for Manual Entry & Save
        if st.session_state.get("show_manual_save"):
            with st.popover("Enter & Save Card Details"):
                card_number = st.text_input("Card Number", max_chars=16, key="save_card")
                expiry = st.text_input("Expiry Date (MM/YY)", key="save_expiry")
                cvv = st.text_input("CVV", max_chars=3, type="password", key="save_cvv")
                if st.button("Save & Process Payment"):
                    if card_number and expiry and cvv:
                        save_card({"card_number": card_number, "expiry": expiry})
                        st.success("Payment in Processed!")  # Updated message
                        reset_payment()
                    else:
                        st.error("Please enter all details correctly.")

    elif st.session_state.get("payment_selection") == "Partial Payment":
        st.warning("You need to pay full payment to proceed.")

    # Reset Payment UI if payment is processed
    if st.session_state.get("payment_success"):
        if st.button("Make Another Payment"):
            reset_payment()

def icd_cpt_codes():
    st.title("Generate the Diagnosis and Procedures")

    audio_file = st.file_uploader("Upload an audio file", type=["mp3", "wav", "ogg","mp4","mkv","m4a"])


    if audio_file is not None:
        # Save the uploaded file temporarily
        with NamedTemporaryFile(delete=False, suffix=audio_file.name) as temp_audio:
            temp_audio.write(audio_file.read())
            temp_path = temp_audio.name

        st.audio(audio_file, format="audio/wav", start_time=0)
        if st.button("Submit"):
            transcription = transcribe_audio_cloud(temp_path)
            os.remove(temp_path) 
            if transcription:
                response = generate_the_icd_cpt_codes(transcription)
                st.subheader("Generated diagnosis and procedures:")
                st.markdown(response)
            else:
                st.error("Transcription failed. Please try again.")
            


def main_page():
    # st.image("Logo-02.png", width=200)
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", ["Transcibe","transcribe and Generate Soap Note", "Payment", "Insurance Extraction","Diagnosis & Procedures","Wound Detection", "Wound Dimension Analysis"])

    if page == "Transcibe":
        transcribe()
    elif page == "Payment":
        payment_ui()
    elif page == "transcribe and Generate Soap Note":
        transcribe_and_generate_soap()
    elif page == "Insurance Extraction":
        main_demo()
    elif page == "Wound Dimension Analysis":
        wound_dimension_page()
    elif page == "Wound Detection":
        wound_detection_page()
    elif page == "Diagnosis & Procedures":
        icd_cpt_codes()
    



if __name__ == "__main__":
    main_page()

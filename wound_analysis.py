import streamlit as st
import requests
import base64
from io import BytesIO
from PIL import Image
import io
import pandas as pd

# FastAPI endpoints
DETECT_WOUND_URL = "https://ai-insights.owccenter.org/detect-wound"
WOUND_DIMENSION_URL = "https://ai-insights.owccenter.org/wound-dimension"

def encode_image(image):
    """Convert image to Base64 encoding."""
    buffered = BytesIO()
    image.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def decode_image(base64_img):
    """Convert Base64 encoding back to an image."""
    image_data = base64.b64decode(base64_img)
    return Image.open(io.BytesIO(image_data))

def get_wound_detection(base64_img):
    """Call FastAPI endpoint for wound detection."""
    payload = {"image_base64": base64_img}  # Updated key to match API expectations
    headers = {"accept": "application/json", "Content-Type": "application/json"}
    print("Sending request to /detect-wound with payload size:", len(base64_img))
    try:
        response = requests.post(DETECT_WOUND_URL, json=payload, headers=headers)
        print("Response status:", response.status_code)
        
        if response.status_code == 200:
            image_data = response.content
            return Image.open(io.BytesIO(image_data))
        return None
    except requests.exceptions.RequestException as e:
        return None

def get_wound_dimensions(base64_img):
    """Call FastAPI endpoint for wound dimensions."""
    payload = {"image_base64": base64_img}  # Updated key to match API expectations
    headers = {"accept": "application/json", "Content-Type": "application/json"}
    print("Sending request to /wound-dimension with payload size:", len(base64_img))
    try:
        response = requests.post(WOUND_DIMENSION_URL, json=payload, headers=headers)
        print("Response status:", response.status_code)
        print("Response content:", response.text)
        
        if response.status_code == 200:
            return response.json()
        return {"error": f"API request failed with status {response.status_code}"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}
    except requests.exceptions.JSONDecodeError:
        return {"error": "Invalid JSON response from API"}

# Streamlit UI
# def wound_analysis_demo():
#     # st.set_page_config(page_title="Wound Analysis", layout="centered")
#     st.title("Wound Detection & Measurement")

#     uploaded_file = st.file_uploader("Upload Wound Image", type=["png", "jpg", "jpeg"], accept_multiple_files=False)

#     detected_image = st.session_state.get("detected_image", None)
#     wound_dimensions = st.session_state.get("wound_dimensions", None)

#     if uploaded_file:
#         st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
#         image = Image.open(uploaded_file)
#         base64_img = encode_image(image)
        
#         if st.button("Detect Wound"):
#             detected_image = get_wound_detection(base64_img)
#             st.session_state["detected_image"] = detected_image
        
#         if detected_image:
#             st.subheader("Detected Wound Image")
#             st.image(detected_image, caption="Processed Image", use_container_width=True)
        
#         if st.button("Get Wound Dimensions"):
#             wound_dimensions = get_wound_dimensions(base64_img)
#             st.session_state["wound_dimensions"] = wound_dimensions
        
#         if wound_dimensions:
#             # st.subheader("Wound Dimensions")
            
#             # Prepare data for the table
#             colors = wound_dimensions.get("colors", {})
#             dimensions = {
#                 "Depth": wound_dimensions.get("depth", "N/A"),
#                 "Area": wound_dimensions.get("area", "N/A"),
#                 "Width": wound_dimensions.get("width", "N/A"),
#                 "Length": wound_dimensions.get("length", "N/A"),
#             }
            
#             # Create DataFrame for better visualization
#             color_df = pd.DataFrame(colors.items(), columns=["Wound Color", "Percentage"])
#             dimension_df = pd.DataFrame(dimensions.items(), columns=["Wound Dimension", "Value"])
            
#             # Display DataFrames as columns
#             col1, col2 = st.columns(2)
#             with col1:
#                 st.write("### Wound Colors")
#                 st.dataframe(color_df, hide_index=True)
#             with col2:
#                 st.write("### Wound Dimensions")
#                 st.dataframe(dimension_df, hide_index=True)


def wound_detection_page():
    """Wound Detection Page"""
    st.title("Wound Detection")
    uploaded_file = st.file_uploader("Upload Wound Image", type=["png", "jpg", "jpeg"], accept_multiple_files=False)
    
    detected_image = st.session_state.get("detected_image", None)
    
    if uploaded_file:
        st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
        image = Image.open(uploaded_file)
        base64_img = encode_image(image)
        
        if st.button("Detect Wound"):
            detected_image = get_wound_detection(base64_img)
            st.session_state["detected_image"] = detected_image
        
        if detected_image:
            st.subheader("Detected Wound Image")
            st.image(detected_image, caption="Processed Image", use_container_width=True)

def wound_dimension_page():
    """Wound Dimension Analysis Page"""
    st.title("Wound Dimension Analysis")
    uploaded_file = st.file_uploader("Upload Wound Image", type=["png", "jpg", "jpeg"], accept_multiple_files=False)
    
    wound_dimensions = st.session_state.get("wound_dimensions", None)
    
    if uploaded_file:
        st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
        image = Image.open(uploaded_file)
        base64_img = encode_image(image)
        
        if st.button("Get Wound Dimensions"):
            wound_dimensions = get_wound_dimensions(base64_img)
            st.session_state["wound_dimensions"] = wound_dimensions
        
        if wound_dimensions:
            colors = wound_dimensions.get("colors", {})
            dimensions = {
                "Depth": wound_dimensions.get("depth", "N/A"),
                "Area": wound_dimensions.get("area", "N/A"),
                "Width": wound_dimensions.get("width", "N/A"),
                "Length": wound_dimensions.get("length", "N/A"),
            }
            
            color_df = pd.DataFrame(colors.items(), columns=["Wound Color", "Percentage"])
            dimension_df = pd.DataFrame(dimensions.items(), columns=["Wound Dimension", "Value"])
            
            col1, col2 = st.columns(2)
            st.write()
            with col1:
                st.write("### Wound Colors")
                st.dataframe(color_df, hide_index=True)
            with col2:
                st.write("### Wound Dimensions")
                st.dataframe(dimension_df, hide_index=True)

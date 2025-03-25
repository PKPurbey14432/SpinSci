import streamlit as st
import boto3
import os
import json
from dotenv import load_dotenv
from utils import prompt, prompt1, icd_cpt_prompt
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_groq import ChatGroq


load_dotenv()


access_key = os.getenv('AWS_ACCESS_KEY_ID')
secret_key = os.getenv('AWS_SECRET_ACCESS_KEY')
region = os.getenv('AWS_REGION')


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    api_key=os.environ.get("GROQ_API_KEY"),
)

def get_textract_client():
    return boto3.client(
        'textract',
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name=region
    )

def extract_text_from_document(document_bytes):
    client = get_textract_client()
    response = client.detect_document_text(Document={'Bytes': document_bytes})
    
    extracted_text = "\n".join(
        [item['Text'] for item in response['Blocks'] if item['BlockType'] == 'LINE']
    )
    
    return extracted_text


def extract_key_info(text):


    _prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                prompt,
            ),
            ("human", "{input}"),
        ]
    )
    chain = _prompt | llm | StrOutputParser()
    response = chain.invoke(
        {
            "input": text,
        }
    )

    return response

def main_demo():
    st.title("Extract the Key Information")
    
    uploaded_files = st.file_uploader(
        "Upload Images or PDFs (Multiple Files Supported)", 
        type=["png", "jpg", "jpeg", "pdf"], 
        accept_multiple_files=True
    )
    
    if not uploaded_files:
        st.warning("Please upload at least one file before proceeding.")
    else:
        if st.button("Extract Text"):
            
            concatenated_text = ""
            
            for uploaded_file in uploaded_files:
                document_bytes = uploaded_file.read()
                
                extracted_text = extract_text_from_document(document_bytes)
                concatenated_text += extracted_text + "\n\n" 
            # print(concatenated_text)
            
            info = extract_key_info(concatenated_text)   
            st.write(info)



def generate_the_icd_cpt_codes(text):
    _prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",icd_cpt_prompt,
            ),
            ("human", "{input}"),
        ]
    )
    chain = _prompt | llm | StrOutputParser()
    response = chain.invoke(
        {
            "input": text,
        }
    )

    return response
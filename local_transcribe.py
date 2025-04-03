import os
from langchain_groq import ChatGroq
from groq import Groq
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from utils import encounter_prompt, evaluation_prompt, soap_prompt

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)


def transcribe_audio_local(filename):
    try:
        with open(filename, "rb") as file:
            transcription = client.audio.transcriptions.create(
                file=(filename, file.read()),
                model="whisper-large-v3-turbo",
                prompt="Specify context or spelling",
                response_format="json",
                language="en",
                temperature=0.0,
            )
        return transcription.text
    except Exception as e:
        print(e)
        return None


llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="llama-3.1-8b-instant",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)


def create_encounter_note(text):
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                encounter_prompt,
            ),
            ("human", "{text}"),
        ]
    )
    chain = prompt | llm | StrOutputParser()

    response = chain.invoke(text)
    return response

def create_soap_note(text):
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", soap_prompt),  # System instruction
            ("human",  text),  # Human input as a mapping
        ]
    )
    chain = prompt | llm | JsonOutputParser()

    response = chain.invoke({"text": text})
    return response


def create_evulation_form(text):
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                evaluation_prompt,
            ),
            ("human", "{text}"),
        ]
    )
    chain = prompt | llm | StrOutputParser()

    response = chain.invoke(text)
    return response


def push_encountet_to_emr():
    pass
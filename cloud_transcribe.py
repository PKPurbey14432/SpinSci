
import os
from dotenv import load_dotenv
import json
from deepgram import DeepgramClient,PrerecordedOptions, FileSource
from datetime import datetime

load_dotenv()


API_KEY = os.getenv("DEEPGRAM_API_KEY")


def transcribe_audio_cloud(AUDIO_FILE):
    try:
        deepgram = DeepgramClient(API_KEY)

        with open(AUDIO_FILE, "rb") as file:
            buffer_data = file.read()

        payload: FileSource = {
            "buffer": buffer_data,
        }

        options = PrerecordedOptions(
            model="nova-2-medical",
            smart_format=True,
            diarize=True,
            language="en-US",
        )

        # STEP 3: Call the transcribe_file method with the text payload and options
        response = deepgram.listen.prerecorded.v("1").transcribe_file(payload, options)
        res = response.to_json(indent=4)
        res = json.loads(res)
        transcriptedText  = res['results']['channels'][0]['alternatives'][0]['transcript']
        # speakerDiarizationText = res['results']['channels'][0]['alternatives'][0]['paragraphs']['transcript']
        # print(transcriptedText)
        # print(speakerDiarizationText)
        return transcriptedText
    except Exception as e:
        print(f"Exception: {e}")
        return None




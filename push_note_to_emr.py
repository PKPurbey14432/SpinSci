import requests
import json
from datetime import datetime
from dotenv import load_dotenv
import os
load_dotenv()
CUSTOMERID = os.getenv("CUSTOMERID")
CSRFTOKEN = os.getenv("CSRFTOKEN")
AUTHTOKEN = os.getenv("AUTHTOKEN")


def post_clinical_summary(api_url, auth_token, csrf_token, payload):
    """
    Sends a POST request to the clinical summary API.

    :param api_url: The URL of the API endpoint.
    :param auth_token: The authorization token.
    :param csrf_token: The CSRF token.
    :param payload: The JSON payload to send.
    :return: The response from the API.
    """
    headers = {
        "Accept": "*/*",
        "Authorization": f"Token {auth_token}",
        "Content-Type": "application/json",
        "X-CSRFTOKEN": csrf_token
    }

    response = requests.post(api_url, headers=headers, data=json.dumps(payload))

    return response.json() if response.status_code == 200 else response.text

def create_payload(patientid, data):

    bullets = data['bullets']
    api_url = "http://13.217.81.11:8000/api/clinical-summary/patient-push"
    auth_token = AUTHTOKEN
    csrf_token = CSRFTOKEN
    date_time_zone = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    # bullets = [{"category":"Reason","text":"Patient presents with ear pressure and dizziness, following a recent COVID and flu infection.","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Hpi","text":"Patient reports ear pressure and dizziness for the past couple of days, following a recent COVID and flu infection. Symptoms include a feeling of something in the ear, hearing loss, and dizziness. Patient denies fever, but reports feeling warm. Patient also reports tension and pressure around the shoulder, but attributes this to the cold.","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Med","text":"Name: None\n\nDose: None\n\nFrequency: None\n\nRoute: None\n\nIndication: None\n\nStatus: None","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Instr","text":"PatientInstructions: Avoid strenuous activities, rest, and stay hydrated. Follow up with primary care physician for further evaluation and treatment.\n\nPlanSummary: Patient will be referred to an ear, nose, and throat specialist for further evaluation and treatment.","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Allergies","text":"Name: None\n\nReaction: None","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Past","text":"Name: Asthma\n\nStatus: None\n\nBegan: None\n\nEnded: None","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Social","text":"Occupation: None\n\nMaritalStatus: None\n\nChildren: None","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Family","text":"Name: Diabetes\n\nRelationship: Sister\n\nStatus: Ongoing\n\nBegan: None\n\nEnded: None","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Surgical","text":"Name: Liposcopic surgery for endometriosis and ovarian cysts\n\nDate: None\n\nLocation: None","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Procedure","text":"CPT: None\n\nICD_10: [{}]","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"},{"category":"Habits","text":"Smoking: Status: Never, PackYears: None\n\nAlcohol: Status: Never, Frequency: None\n\nDrugs: Substance: None, Status: Never, Amount: None","version":1,"sequence":0,"author":4189,"updated_date":"2024-03-15T14:30:00Z"}]
   
    payload = {
        "Meta": {
            "DataModel": "Clinical Summary",
            "EventType": "PatientPush",
            "EventDateTime": date_time_zone,
            "Test": False,
            "Source": {
                "ID": CUSTOMERID,
                "Name": "CUSTOMERID"
            }
        },
        "payload": {
            "type": "Office Visit Note",
            "patient": patientid,
            "physician": 141168605921282,
            "practice": "141168601595908",
            "document_date": date_time_zone,
            "chart_date": date_time_zone,
            "template": "Complete H&P (1 col)",
            "bullets": bullets
        }
    }

    response, status_code = post_clinical_summary(api_url, auth_token, csrf_token, payload)
    return status_code

# create_payload()
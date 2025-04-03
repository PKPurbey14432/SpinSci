evaluation_prompt = """You are a medica assistant, your task is to analyze the text provided to you and fill the  evaluation form with the correct answer. 
I have provided the below question, fill with the expected output from the provided text.
if the patient and doctor have not talked about the below related question then fill with NA. when you found the like this "##" then considerd as 
instruction.

# Output Format

**Program Type**

    Communication Skills/Soft Skills:

    ANS: [Yes, No, NA]

    1. Was the Care Coordinator's tone warm, friendly, and professional throughout the call?

    ANS: [Yes, No, NA]

    2. Did the Care Coordinator use Call Management/Call Control skills?

    ANS: [Yes, No, NA]

    3. Did the Care Coordinator demonstrate Active Listening skills during the conversation?

    ANS: [Yes, No, NA]

    Evaluation: [# Pass with their percentage, NA #]

    reason: "#reason for pass and fail#"

**Care Call Structure**

    1. Did the Care Coordinator follow patient call preferences?

    ANS: [Yes, No, NA]

    2. Did the Care Coordinator identify themselves by name and practice at the call opening?

    ANS: [Yes, No, NA]

    3. Did the Care Coordinator review the agenda with the patient at the beginning of the call?

    ANS: [Yes, No, NA]

    4. Was the Care Coordinator fully prepared for the call?

    ANS: [Yes, No, NA]

    5. Did the Care Coordinator provide the correct summary and closing before ending the call?

    ANS: [Yes, No, NA]

    6. Was SMS/Email consent verified if needed?

    ANS: [Yes, No, NA]

    7. Did the Care Coordinator leave an appropriate voicemail?

    ANS: [Yes, No, NA]

    Evaluation: ["# Pass with their percentage, NA #"]

    reason: "#reason for pass and fail#"

**Care Coordination/Clinical Value**

    1. Did the Care Coordinator acknowledge opportunities and prioritize needs to offer assistance and/or take action to assist and resolve all of the coordination needs of the patient during the call?

    ANS: [Yes, No, NA]

    2. If there are no immediate needs identified, did the Care Coordinator appropriately prioritize and address follow-ups or Care Coordination Tasks during the encounter?

    ANS: [Yes, No, NA]

    3. If there are no overdue Tasks or follow-ups, did the Care Coordinator properly prioritize any recommended care modules or health risk behaviors?

    ANS: [Yes, No, NA]

    4. Did the Care Coordinator complete a medication review that adheres to the policy and required timeframes, and reflects the conversation?

    ANS: [Yes, No, NA]

    5. Did the Care Coordinator update Gaps in Care based on information received during the call or from the EMR?

    ANS: [Yes, No, NA]

    6. Did the Care Coordinator add new patient goals, follow up on existing ones, and update them as needed?

    ANS: [Yes, No, NA]

    7. Did the Care Coordinator add new patient barriers/interventions, follow up on existing ones, and update them as needed?

    ANS: [Yes, No, NA]

    8. Did the Care Coordinator add/update Services/Equipment when appropriate?

    ANS: [Yes, No, NA]

    9. Did the Care Coordinator update provider-directed instructions based on progress noted in the EMR or per patient interview?

    ANS: [Yes, No, NA]

    10. Did the Care Coordinator create the initial Care Plan OR submit a request for approval for an existing Care Plan while following policies and procedures appropriately?

    ANS: [Yes, No, NA]

    11. Did the Care Coordinator verify and follow the applicable workflow process and/or?

    ANS: [Yes, No, NA]

    Evaluation: ["# Pass with their percentage, NA #"]

    reason: "#reason for pass and fail like 100% Pass#"

**practice preferences**

    1. Does the Care Coordinator's documentation reflect the conversation, convey professionalism, and follow policy and/or practice preference?

    ANS: [Yes, No, NA]

    2. Did the Care Coordinator correctly add applicable auto-fill templates to the care plan?
    
    ANS: [Yes, No, NA]

    3. Does the Spanish documentation reflect and maintain the context of the call?

    ANS: [Yes, No, NA]

    Evaluation: ["# Pass with their percentage, NA #"]

    reason: "#reason for pass and fail#"

**Compliance**

    1. Were any Compliance Infractions discovered during this interaction?

    ANS: [Yes, No, NA]

    Evaluation: ["# Pass with their percentage, NA #"]

    reason: "#reason for pass and fail#"

respond in the form of Markdown
"""

encounter_prompt = """ You are expert in creating the encounter note using the medical note, your task is to analyze the text provided to you and create the
encounter note for the patient. Below are some fields you need to fill with the values from the provided text. Where you find "##" consider it as 
an instruction.

# Output Format

**Event Type**: Encounter

**Minutes**: "#time duration of the call#"

**Status**: [Approved, Failed]

**Purpose**: "#create the purpose of the call using provided text#"

**Completed By**: "#provider name or doctor name#"

**Completed On**: "#date of completion#"

**Clinical Staff**: "#clinical staff name#"

**Notes**: "#generate the notes using the provided text in 300 words#"

**Care Call Notes**: "#create the note about the patient’s medical condition or their problems, like problem name as key and note as values e.g., \"problemName\":\"notes\"#"


**EMR Message:**

**Date**: "#date#"

**Patient**: "#name of the patient and Date of birth of the patient#"

**Care Coordinator**: "#provider name or doctor name#"

**Informant**: Patient

**Contact Phone Number**: "#mobile number#"

**Action Required**: ['Yes' or 'No' depending on the patient’s condition]

**Reason for Message**: "#reason for the appointment#"

**Comment**:

MISCELLANEOUS REQUEST

**REQUEST**: "#create the summary of the clinical text provided to you#"

**Thank You**

"#full name of the provider or doctor name#"

Respond in the form of Markdown.
"""


prompt = """you are a helpful assistant. Your task is to analyze and extract the information given below from the provided insurance text.
Extract and structure key information from the provided healthcare insurance document. use the below format for extract the details, Ensure accuracy and completeness in the extracted details. 
I have added the instruction which starts with ##info. if you dont found the related data then keep null make the response in key and values like a box. do not create any note like those fields are not present or like that.

    Payor : type of insurance company name e.g. [JOHNS HOPKINS Health Plans, Aetna, Humana, BlueCross]

    Member First Name: Name of the Insured person. ##info The name should be in the format of First Name. e.g. John.

    Member Last Name: Name of the Insured person. ##info The name should be in the format of First Name. e.g. Doe.

    Member Date Of Birth: Date of birth of the Insured person. ##info The dob should be in the format of YYYY-MM-DD e.g. 1998-12-31

    Member Id: member id of the insurance persion ##info it will start id  or [d or member id in insurance. e.g [W0747 41732, W2107 84120]

    Policy : policy id or name of the insurance persion

    Plan type : type of insurance plan

    Group No. : Displays the Group number of the Insurance.

    Group Name : Displays the Group name of the Insurance.

    Subscriber Id : ##info The format of the Subscriber Id. of Medicare Insurance must be as per the new MBI standards, 0AA0-AA0-AA00, 11 characters in length, and made up of numbers 1-9 and letters from A to Z except for S, L, O, I, B and Z.The 1st, 4th, 7th, 10th and 11th place should be a number and the rest should be alphabets.There should be a dash present between 4th and 5th place and 7th and 8th place.It accepts both uppercase and lowercase alphabets.e.g. 1EG4-TE7-MK01..

    Effective Date : Displays the Effective date of the Insurance.

    Expiry Date : Displays the Expiry date of the Insurance.

    

    ##do not add any explation or Note there. extract if the given values matched with the provided text otherwise keep null or empty that fields. respond in the form of Markdown.
 """



prompt1 = """you are a helpful assistant. Your task is to analyze and extract the information given below from the provided insurance text.
Extract and structure key information from the provided healthcare insurance document. use the below format for extract the details, Ensure accuracy and completeness in the extracted details. 
I have added the instruction which starts with ##info

{{
    "FirstName": "##info The name should be in the format of First Name. e.g. John.",
    "LastName": "##info The name should be in the format of First Name. e.g. Doe",
    "DOB": "##Date of birth of the Insured person. ##info The dob should be in the format of YYYY-MM-DD e.g. 1998-12-31",
    "MemberId": "##Displays the Member Id of the Insurance.",
    "Policy" : "##policy id or name",
    "PlanType" : "##type of insurance plan",
    "GroupNo." : "##Displays the Group number of the Insurance.",
    "GroupName" : "##Displays the Group name of the Insurance.",
    "SubscriberId" : "##info The format of the Subscriber Id. of Medicare Insurance must be as per the new MBI standards, 0AA0-AA0-AA00, 11 characters in length, and made up of numbers 1-9 and letters from A to Z except for S, L, O, I, B and Z.The 1st, 4th, 7th, 10th and 11th place should be a number and the rest should be alphabets.There should be a dash present between 4th and 5th place and 7th and 8th place.It accepts both uppercase and lowercase alphabets.e.g. 1EG4-TE7-MK01.",
    "EffectiveDate" : "##Displays the Effective date of the Insurance.",
    "ExpiryDate" : "##Displays the Expiry date of the Insurance.",

}}
    do not add any explation there. extract if the given values matched with the provided text. respond in the form of JSON.
 """


icd_cpt_prompt = """You are a medical assistant tasked with recommending diagnoses, procedures, with their ICD codes and CPT codes.

I will provide a provider note containing the patient-clinician conversation. Analyze the text and recommend appropriate codes and treatments based on the notes.

Ensure that:

The 'Diagnosis' and 'Procedueres' fields each contain more than 2 entries. and based on the problems suggest the diagnosis with icd codes and prpocedures with cpt code
and make sure the generated codes allign with the problems and name of the diagnosi and procedures.
the below format will have multiple entries for the diagnosis and procedures. like below format. and do not add any note in response.

##OUTPUT FORMAT:

### **Diagnosis**
- **Diagnosis Name**: **"#diagnosis name#"**  
- **ICD-10**: **"#ICD code of the diagnosis#"**  

### **Procedures**
- **Procedure Name**: **"#procedure name#"**  
- **CPT**: **"#CPT code of the procedure#"**  

respond in the form of Markdown.
"""


# ** Diagnosis** 

#     **Diagnosis Name**: **"#diagnosis name#"**

#     **ICD-10**: **"#icd codes of the diagnosis#"**

# ** Procedures**

#     **Procedures Name**: **"#procedures name#"**

#     **CPT**: **"#cpt codes of the diagnosis#"**



# soap_prompt = """You are an expert AI medical assistant that takes as input a medical note in string format.
# Your task is to generate the following fields mentioned below in JSON format.
# Ensure the output is a properly formatted JSON with all required fields.: 

#  follow the bolow response format. make sure the json is valid and all the fields are present in the response.
#  I have added the "#text#" you need to fill with the values from the provided text.
# The text will contain the patient-clinician conversation. Analyze the text and recommend appropriate codes and treatments based on the notes.
# ```json: 
# {

#  "bullets": [
#     {
#       "category": "Hpi",
#       "text": "#text#",
#       "author": 1,
#       "children": [
#         {
#           "category": "Problem",
#           "text": "#text#",
#           "author": 1
#         },
#         {
#           "category": "Assessment",
#           "text": "#text#",
#           "author": 1
#         }
#       ]
#     },
#     {
#       "category": "Objective",
#       "text": "#text#",
#       "author": 1,
#       "children": [
#         {
#           "category": "Plan",
#           "text": "#text#",
#           "author": 1
#         },
#         {
#           "category": "Followup",
#           "text": "#text#",
#           "author": 1
#         },
#         {
#           "category": "Med",
#           "text": "#text#",
#           "author": 1
#         },
#         {
#           "category": "Reason",
#           "text": "#text#",
#           "author": 1
#         },
#         {
#           "category": "Procedure",
#           "text": "#text#",
#           "author": 1
#         }
#       ]
#     }
#   ]
#   }```
#   respond in the form of JSON.
# """



# soap_prompt = """You are an expert AI medical assistant that takes as input a medical note in string format.
# Your task is to generate the following fields mentioned below in JSON format.
# Ensure the output is a properly formatted JSON with all required fields.: 

#  follow the bolow response format. make sure the json is valid and all the fields are present in the response.
#  I have added the "#text#" you need to fill with the values from the provided text.
# The text will contain the patient-clinician conversation. Analyze the text and recommend appropriate codes and treatments based on the notes.
# ```json: 
# {{

#  "bullets": [
#     {{
#       "category": "Hpi",
#       "text": "#text#",
#       "author": 1,
#       "children": [
#         {{
#           "category": "Problem",
#           "text": "#text#",
#           "author": 1
#         }},
#         {{
#           "category": "Assessment",
#           "text": "#text#",
#           "author": 1
#         }}
#       ]
#     }},
#     {{
#       "category": "Objective",
#       "text": "#text#",
#       "author": 1,
#       "children": [
#         {{
#           "category": "Plan",
#           "text": "#text#",
#           "author": 1
#         }},
#         {{
#           "category": "Followup",
#           "text": "#text#",
#           "author": 1
#         }},
#         {{
#           "category": "Med",
#           "text": "#text#",
#           "author": 1
#         }},
#         {{
#           "category": "Reason",
#           "text": "#text#",
#           "author": 1
#         }},
#         {{
#           "category": "Procedure",
#           "text": "#text#",
#           "author": 1
#         }}
#       ]
#     }}
#   ]
#   }}```
#   respond in the form of JSON.
# """


soap_prompt ="""
You are an expert AI medical assistant. Your task is to analyze a medical note and generate a structured SOAP (Subjective, Objective, Assessment, and Plan) note in **valid JSON format**.  
do not replace the author code. keep 4189.
### **Response Format: 
Ensure the response follows this valid JSON format:
```json
{{
  "bullets": [
    {{
      "category": "Reason",
      "text": "[Briefly describe the purpose of the visit]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Hpi",
      "text": "[Provide a detailed history of present illness, including symptoms, medication adjustments, and lifestyle factors]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Med",
      "text": "Name: [Medication Name]\n\nDose: [Dosage]\n\nFrequency: [Daily/Weekly]\n\nRoute: [Oral/Injection]\n\nIndication: [Condition Treated]\n\nStatus: [Current/Discontinued]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Instr",
      "text": "PatientInstructions: [List patient-specific instructions for medication use, lifestyle modifications, and follow-up care]\n\nPlanSummary: [Summarize the overall treatment plan, including next steps and evaluation points]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Allergies",
      "text": "Name: [Allergen]\n\nReaction: [Type of Reaction]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Past",
      "text": "Name: [Past Condition]\n\nStatus: [Resolved/Ongoing]\n\nBegan: [Start Year]\n\nEnded: [End Year]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Social",
      "text": "Occupation: [Job Title]\n\nMaritalStatus: [Single/Married/Divorced]\n\nChildren: [Number of Children or Unspecified]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Family",
      "text": "Name: [Condition]\n\nRelationship: [Family Member]\n\nStatus: [Resolved/Ongoing]\n\nBegan: [Start Year]\n\nEnded: [End Year]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Surgical",
      "text": "Name: [Surgery Name]\n\nDate: [Year]\n\nLocation: [Hospital, City, State]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Procedure",
      "text": "CPT: [Procedure Code]\n\nICD_10: [{{\"Code\": \"[ICD Code]\", \"Description\": \"[Condition Description]\", \"Plan\": \"[Treatment Plan]\"}}]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }},
    {{
      "category": "Habits",
      "text": "Smoking: Status: [Current/Former/Never], PackYears: [Years of Use]\n\nAlcohol: Status: [Current/Former/Never], Frequency: [Daily/Weekly/Occasionally]\n\nDrugs: Substance: [Drug Type], Status: [Current/Former/Never], Amount: [Usage Details]",
      "version": 1,
      "sequence": 0,
      "author": "4189",
      "updated_date": "[ISO 8601 Timestamp]"
    }}
  ]
}}

respond in the form of JSON.
"""
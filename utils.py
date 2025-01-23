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

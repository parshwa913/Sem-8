# chatbot.py

from forensic_data import forensic_kb


def detect_intent(query):

    query = query.lower()

    if "disk" in query or "image" in query:
        return "disk_imaging"

    elif "email" in query:
        return "email_forensics"

    elif "malware" in query or "virus" in query:
        return "malware_analysis"

    elif "log" in query:
        return "log_analysis"

    elif "custody" in query:
        return "chain_of_custody"

    elif "legal" in query or "law" in query:
        return "legal_procedures"

    elif "evidence" in query:
        return "digital_evidence"

    else:
        return None


def get_response(query):

    intent = detect_intent(query)

    if intent and intent in forensic_kb:

        steps = forensic_kb[intent]

        reply = "Recommended Forensic Procedure:\n\n"

        for i, step in enumerate(steps, 1):
            reply += f"{i}. {step}\n"

        return reply

    else:
        return "❌ Sorry, I couldn't understand. Please ask about digital forensics topics."
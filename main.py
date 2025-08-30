from connection import USER_TYPE

user_type = USER_TYPE.lower()

def medical_insturctions(user_type):
    if USER_TYPE == "patient":
        return {
            "tone":  "empathetic and supportive",
            "language": "simple and easy to understand",
            "response" : "I understad your concern. This condition just means some extra care. Don't worry, it's manageable."            
        }
    elif USER_TYPE == "medical_student":
        return {
            "tone": "educational , supportive",
            "language": "moderate medical terminology with explanation",
            "response": "This condition is called 'hypertension' (high boold pressure). It's important to understand how lifstyle changes can help it."
        }
    elif USER_TYPE == "doctor":
        return {
            "tone": "professional, concise",
            "language" : "clinical termonolgy, abbreviations",
            "response" : "DX : Hypertension. Recommend lifestyle modification, monitor BP, consider initiating ACE inhibitors if uncontrolled."
        }
    else:
        return{
            "tone": "neutral",
            "language" : "default",
            "response": "Invaild user type. Please choose patient, medical_student, or doctor."
        }
if __name__ == "__main__":
    print(f"User  Type: {USER_TYPE}")
    print("Agent Respone:")
    print(medical_insturctions(USER_TYPE)["response"])
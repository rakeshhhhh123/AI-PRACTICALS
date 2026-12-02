rules = [
    ({"fever", "cough", "fatigue"}, "Flu"),
    ({"fever", "rash"}, "Measles"),
    ({"sneezing", "runny_nose"}, "Common Cold"),
    ({"headache", "nausea", "sensitivity_to_light"}, "Migraine")
]

def diagnose(symptoms):
    inferred = set(symptoms)
    diagnoses = []
    for conditions, disease in rules:
        if conditions.issubset(inferred):
            diagnoses.append(disease)
    return diagnoses if diagnoses else ["Unknown condition - consult a doctor"]

patient_symptoms = ["fever", "cough", "fatigue", "headache"]
print("Patient Symptoms:", patient_symptoms)
print("Diagnosis:", diagnose(patient_symptoms))

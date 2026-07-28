"""
Task 9: Create a Disease Diagnosis Program"""

# d. Mapping of symptom pairs ] to a diagnosis.
# frozenset means {"fever", "chills"} matches regardless of order of symptom entered 
DIAGNOSIS_RULES = {
    frozenset({"fever", "chills"}): "Malaria",
    frozenset({"fever", "joint pain"}): "Typhoid",
    frozenset({"cough", "chest pain"}): "Pneumonia",
    frozenset({"fatigue", "frequent urination"}): "Diabetes",
    frozenset({"fatigue", "thirst"}): "Diabetes",
    frozenset({"cough", "fever"}): "Pneumonia",
    frozenset({"abdominal pain", "fever"}): "Typhoid",
}


def display_welcome_message():
    """a. Display a welcome message."""
    print("_____________________________________")
    print("     Welcome to Jeshi Hospital   ")
    print("______________________________________")


def capture_patient_details():
    """b. Capture patient details: name, gender, age, residence."""
    name = input("Patient name: ")
    gender = input("Gender (M/F): ")
    age = int(input("Age: "))
    residence = input("Place of residence: ")
    return {
        "name": name,
        "gender": gender,
        "age": age,
        "residence": residence,
    }


def capture_symptoms():
    """c. Capture two symptoms from the user."""
    print("\nPlease enter two symptoms you are experiencing.")
    print("Examples: fever, chills, cough, chest pain, joint pain,")
    print("fatigue, frequent urination, thirst, abdominal pain")
    symptom_1 = input("Symptom 1: ").strip().lower()
    symptom_2 = input("Symptom 2: ").strip().lower()
    return symptom_1, symptom_2


def diagnose(symptom_1, symptom_2):
    """d. & e. Match the symptom pair to a diagnosis using the rules
    dictionary; handle unrecognised combinations gracefully."""
    symptom_pair = frozenset({symptom_1, symptom_2})

    if symptom_pair in DIAGNOSIS_RULES:
        return DIAGNOSIS_RULES[symptom_pair]
    else:
        # e. Handle unrecognised symptom combinations
        return ("Unable to determine a specific diagnosis from these "
                "symptoms. Please consult a doctor for further "
                "examination.")


def display_result(patient, symptom_1, symptom_2, diagnosis):
    """f. Display formatted output: symptoms entered and diagnosis."""
    print("\n============ DIAGNOSIS REPORT ============")
    print(f"Patient Name : {patient['name']}")
    print(f"Gender       : {patient['gender']}")
    print(f"Age          : {patient['age']}")
    print(f"Residence    : {patient['residence']}")
    print("____________________________________________")
    print(f"Symptom 1    : {symptom_1}")
    print(f"Symptom 2    : {symptom_2}")
    print("_____________________________________________")
    print(f"Diagnosis    : {diagnosis}")
    print("_____________________________________________")


def main():
    display_welcome_message()
    patient = capture_patient_details()
    symptom_1, symptom_2 = capture_symptoms()
    diagnosis = diagnose(symptom_1, symptom_2)
    display_result(patient, symptom_1, symptom_2, diagnosis)


if __name__ == "__main__":
    main()

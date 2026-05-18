import joblib
import pandas as pd
from pathlib import Path

MODEL_PATH = Path("/app/model/modelo_alzheimer_pipeline_v1.pkl")
model = joblib.load(MODEL_PATH)

FEATURES = [
    "Age",
    "Gender",
    "Ethnicity",
    "EducationLevel",
    "BMI",
    "Smoking",
    "AlcoholConsumption",
    "PhysicalActivity",
    "DietQuality",
    "SleepQuality",
    "FamilyHistoryAlzheimers",
    "CardiovascularDisease",
    "Diabetes",
    "Depression",
    "HeadInjury",
    "Hypertension",
    "SystolicBP",
    "DiastolicBP",
    "CholesterolTotal",
    "CholesterolLDL",
    "CholesterolHDL",
    "CholesterolTriglycerides",
    "MMSE",
    "FunctionalAssessment",
    "MemoryComplaints",
    "BehavioralProblems",
    "ADL",
    "Confusion",
    "Disorientation",
    "PersonalityChanges",
    "DifficultyCompletingTasks",
    "Forgetfulness"
]

def predict(data: dict):
    # CLAVE: DataFrame con nombres de columnas EXACTOS
    df = pd.DataFrame([data], columns=FEATURES)

    y = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1]

    return int(y), float(prob)

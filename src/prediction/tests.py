from django.test import TestCase
from rest_framework.test import APIClient

class PredictionTest(TestCase):

    def test_predict(self):
        client = APIClient()
        response = client.post('/api/predict/', {
            "Age": 70,
            "Gender": 1,
            "Ethnicity": 0,
            "EducationLevel": 2,
            "BMI": 25.3,
            "Smoking": 0,
            "AlcoholConsumption": 1.1,
            "PhysicalActivity": 2.0,
            "DietQuality": 3.0,
            "SleepQuality": 2.5,
            "FamilyHistoryAlzheimers": 1,
            "CardiovascularDisease": 0,
            "Diabetes": 0,
            "Depression": 0,
            "HeadInjury": 0,
            "Hypertension": 1,
            "SystolicBP": 130,
            "DiastolicBP": 85,
            "CholesterolTotal": 190,
            "CholesterolLDL": 120,
            "CholesterolHDL": 50,
            "CholesterolTriglycerides": 150,
            "MMSE": 26,
            "FunctionalAssessment": 3.5,
            "MemoryComplaints": 1,
            "BehavioralProblems": 0,
            "ADL": 5.5,
            "Confusion": 0,
            "Disorientation": 0,
            "PersonalityChanges": 0,
            "DifficultyCompletingTasks": 0,
            "Forgetfulness": 1
        }, format='json')

        self.assertEqual(response.status_code, 200)

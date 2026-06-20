import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
from faker import Faker

fake = Faker()

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

NUM_PATIENTS = 1000
NUM_PROVIDERS = 50
NUM_ENCOUNTERS = 3000


def random_date(start_year=2023, end_year=2026):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 6, 1)
    return start + timedelta(days=random.randint(0, (end - start).days))


def generate_patients():
    rows = []
    for i in range(1, NUM_PATIENTS + 1):
        dob = fake.date_of_birth(minimum_age=1, maximum_age=90)
        rows.append({
            "patient_id": f"P{i:05d}",
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "gender": random.choice(["Male", "Female", "Other"]),
            "date_of_birth": dob,
            "city": fake.city(),
            "state": fake.state(),
            "insurance_type": random.choice(["Private", "Medicare", "Medicaid", "Self Pay"]),
            "created_at": random_date(2022, 2024)
        })
    return pd.DataFrame(rows)


def generate_departments():
    departments = [
        "Emergency", "Cardiology", "Orthopedics", "Neurology",
        "Oncology", "Pediatrics", "Radiology", "General Medicine"
    ]
    return pd.DataFrame([
        {"department_id": f"D{i+1:03d}", "department_name": dept}
        for i, dept in enumerate(departments)
    ])


def generate_providers(departments):
    rows = []
    for i in range(1, NUM_PROVIDERS + 1):
        dept = departments.sample(1).iloc[0]
        rows.append({
            "provider_id": f"PR{i:04d}",
            "provider_name": fake.name(),
            "specialty": dept["department_name"],
            "department_id": dept["department_id"]
        })
    return pd.DataFrame(rows)


def generate_encounters(patients, providers):
    encounter_types = ["Inpatient", "Outpatient", "Emergency"]
    rows = []

    for i in range(1, NUM_ENCOUNTERS + 1):
        patient = patients.sample(1).iloc[0]
        provider = providers.sample(1).iloc[0]

        admit_date = random_date(2023, 2026)
        encounter_type = random.choice(encounter_types)

        if encounter_type == "Inpatient":
            discharge_date = admit_date + timedelta(days=random.randint(1, 12))
        elif encounter_type == "Emergency":
            discharge_date = admit_date + timedelta(hours=random.randint(2, 24))
        else:
            discharge_date = admit_date + timedelta(hours=random.randint(1, 6))

        rows.append({
            "encounter_id": f"E{i:06d}",
            "patient_id": patient["patient_id"],
            "provider_id": provider["provider_id"],
            "department_id": provider["department_id"],
            "encounter_type": encounter_type,
            "admit_datetime": admit_date,
            "discharge_datetime": discharge_date,
            "discharge_status": random.choice(["Home", "Transferred", "Expired", "Against Medical Advice"])
        })

    return pd.DataFrame(rows)


def generate_diagnoses(encounters):
    diagnosis_codes = [
        ("I10", "Hypertension"),
        ("E11", "Type 2 Diabetes"),
        ("J18", "Pneumonia"),
        ("I21", "Acute Myocardial Infarction"),
        ("N39", "Urinary Tract Infection"),
        ("S72", "Femur Fracture"),
        ("C50", "Breast Cancer"),
        ("G40", "Epilepsy")
    ]

    rows = []
    for _, enc in encounters.iterrows():
        code, desc = random.choice(diagnosis_codes)
        rows.append({
            "diagnosis_id": f"DX{len(rows)+1:06d}",
            "encounter_id": enc["encounter_id"],
            "patient_id": enc["patient_id"],
            "diagnosis_code": code,
            "diagnosis_description": desc,
            "is_primary": True
        })

    return pd.DataFrame(rows)


def generate_lab_orders_and_results(encounters):
    tests = [
        "Complete Blood Count",
        "Blood Glucose",
        "Lipid Panel",
        "Liver Function Test",
        "Kidney Function Test",
        "Troponin",
        "Hemoglobin A1C"
    ]

    orders = []
    results = []

    for i in range(1, 4001):
        enc = encounters.sample(1).iloc[0]
        ordered_at = pd.to_datetime(enc["admit_datetime"]) + timedelta(hours=random.randint(1, 48))
        resulted_at = ordered_at + timedelta(hours=random.randint(1, 72))

        lab_order_id = f"LO{i:06d}"

        orders.append({
            "lab_order_id": lab_order_id,
            "encounter_id": enc["encounter_id"],
            "patient_id": enc["patient_id"],
            "test_name": random.choice(tests),
            "ordered_at": ordered_at,
            "order_status": random.choice(["Ordered", "Collected", "Completed"])
        })

        results.append({
            "lab_result_id": f"LR{i:06d}",
            "lab_order_id": lab_order_id,
            "encounter_id": enc["encounter_id"],
            "patient_id": enc["patient_id"],
            "resulted_at": resulted_at,
            "result_value": round(random.uniform(10, 250), 2),
            "result_status": random.choice(["NORMAL", "HIGH", "LOW", "CRITICAL"])
        })

    return pd.DataFrame(orders), pd.DataFrame(results)


def generate_claims(encounters):
    rows = []

    for i, (_, enc) in enumerate(encounters.iterrows(), start=1):
        claim_amount = round(random.uniform(500, 50000), 2)
        paid_amount = round(claim_amount * random.uniform(0.4, 1.0), 2)

        rows.append({
            "claim_id": f"C{i:06d}",
            "encounter_id": enc["encounter_id"],
            "patient_id": enc["patient_id"],
            "claim_amount": claim_amount,
            "paid_amount": paid_amount,
            "claim_status": random.choice(["Submitted", "Approved", "Denied", "Pending"]),
            "submitted_date": pd.to_datetime(enc["discharge_datetime"]) + timedelta(days=random.randint(1, 15))
        })

    return pd.DataFrame(rows)


def main():
    patients = generate_patients()
    departments = generate_departments()
    providers = generate_providers(departments)
    encounters = generate_encounters(patients, providers)
    diagnoses = generate_diagnoses(encounters)
    lab_orders, lab_results = generate_lab_orders_and_results(encounters)
    claims = generate_claims(encounters)

    datasets = {
        "patients": patients,
        "departments": departments,
        "providers": providers,
        "encounters": encounters,
        "diagnoses": diagnoses,
        "lab_orders": lab_orders,
        "lab_results": lab_results,
        "claims": claims,
    }

    for name, df in datasets.items():
        output_path = RAW_DIR / f"{name}.csv"
        df.to_csv(output_path, index=False)
        print(f"Created {output_path} with {len(df):,} rows")


if __name__ == "__main__":
    main()

"""
Seed script to populate database with sample patient data and health records.
This script creates realistic blood work analysis data with real biomarkers.

Usage:
    1. Make sure your .env file is configured with SECRET_KEY and ENCRYPTION_KEY
    2. Activate your virtual environment
    3. Run: python seed_data.py

The script will create:
    - A doctor user (doctor@medinsight.com / password123)
    - 15 sample patients with realistic demographics
    - 1-3 lab reports per patient
    - Comprehensive blood work data including:
      * Complete Blood Count (CBC): WBC, RBC, Hemoglobin, Hematocrit, Platelets, MCV, MCH, MCHC, RDW
      * WBC Differential: Neutrophils, Lymphocytes, Monocytes, Eosinophils, Basophils
      * Metabolic Panel: Glucose, Creatinine, BUN
      * Lipid Panel: Total Cholesterol, LDL, HDL, Triglycerides
      * Liver Function: ALT, AST, Bilirubin, Alkaline Phosphatase
      * Additional Markers: Iron, Ferritin, Vitamin B12, Folate, Vitamin D, TSH

All biomarker values are within realistic reference ranges based on age and gender.
"""
import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import User, Patient, Report, ParsedData, UserRole
from app.core.security import get_password_hash, encrypt_data
from app.core.config import settings
import hashlib
import os
import json


def generate_realistic_blood_work(patient_age: int, patient_gender: str = "M") -> dict:
    """
    Generate realistic blood work data based on patient demographics.
    Returns a dictionary with biomarker values similar to real lab reports.
    """
    # Reference ranges (adult values)
    # Male ranges for RBC, Hemoglobin, Hematocrit
    is_male = patient_gender.upper() == "M"
    
    # Complete Blood Count (CBC)
    wbc = round(random.uniform(4.0, 10.0), 1)  # x10³/µL
    rbc_male = round(random.uniform(4.7, 6.1), 2)  # x10⁶/µL
    rbc_female = round(random.uniform(3.8, 4.8), 2)  # x10⁶/µL
    rbc = rbc_male if is_male else rbc_female
    
    hgb_male = round(random.uniform(13.8, 17.2), 1)  # g/dL
    hgb_female = round(random.uniform(12.0, 15.0), 1)  # g/dL
    hemoglobin = hgb_male if is_male else hgb_female
    
    hct_male = round(random.uniform(40.7, 50.3), 1)  # %
    hct_female = round(random.uniform(36.0, 44.0), 1)  # %
    hematocrit = hct_male if is_male else hct_female
    
    platelets = round(random.uniform(150, 450), 0)  # x10³/µL
    mcv = round(random.uniform(80, 100), 1)  # fL
    mch = round(random.uniform(27, 33), 1)  # pg
    mchc = round(random.uniform(32, 36), 1)  # g/dL
    rdw = round(random.uniform(11.5, 14.5), 1)  # %
    
    # WBC Differential (percentages)
    neutrophils = round(random.uniform(40, 75), 1)  # %
    lymphocytes = round(random.uniform(15, 42), 1)  # %
    monocytes = round(random.uniform(0, 10), 1)  # %
    eosinophils = round(random.uniform(0, 5), 1)  # %
    basophils = round(random.uniform(0, 2), 1)  # %
    
    # Metabolic Panel
    glucose = round(random.uniform(65, 99), 0)  # mg/dL (fasting)
    creatinine = round(random.uniform(0.6, 1.2), 2)  # mg/dL (male) or 0.5-1.1 (female)
    if not is_male:
        creatinine = round(random.uniform(0.5, 1.1), 2)
    bun = round(random.uniform(7, 20), 1)  # mg/dL (Blood Urea Nitrogen)
    
    # Lipid Panel
    total_cholesterol = round(random.uniform(150, 250), 0)  # mg/dL
    ldl = round(random.uniform(70, 160), 0)  # mg/dL
    hdl_male = round(random.uniform(40, 60), 0)  # mg/dL
    hdl_female = round(random.uniform(50, 70), 0)  # mg/dL
    hdl = hdl_male if is_male else hdl_female
    triglycerides = round(random.uniform(50, 200), 0)  # mg/dL
    
    # Liver Function Tests
    alt = round(random.uniform(7, 56), 0)  # U/L (male) or 7-35 (female)
    if not is_male:
        alt = round(random.uniform(7, 35), 0)
    ast = round(random.uniform(10, 40), 0)  # U/L
    bilirubin_total = round(random.uniform(0.1, 1.2), 2)  # mg/dL
    alkaline_phosphatase = round(random.uniform(44, 147), 0)  # U/L
    
    # Additional Markers
    iron = round(random.uniform(50, 170), 0)  # µg/dL
    ferritin = round(random.uniform(15, 200), 0)  # ng/mL
    vitamin_b12 = round(random.uniform(300, 900), 0)  # pg/mL
    folate = round(random.uniform(1.8, 9.0), 1)  # ng/mL
    vitamin_d = round(random.uniform(20, 50), 1)  # ng/mL
    
    # TSH (Thyroid Stimulating Hormone)
    tsh = round(random.uniform(0.4, 4.0), 2)  # mIU/L
    
    # Sometimes add slight abnormalities for realism (10% chance)
    if random.random() < 0.1:
        # Slightly elevated LDL
        ldl = round(random.uniform(160, 190), 0)
    elif random.random() < 0.1:
        # Slightly low hemoglobin (mild anemia)
        hemoglobin = round(random.uniform(10.5, 11.9), 1) if is_male else round(random.uniform(9.5, 11.9), 1)
    elif random.random() < 0.1:
        # Slightly elevated glucose (pre-diabetic range)
        glucose = round(random.uniform(100, 125), 0)
    
    # Structure data similar to how parse_lab_values returns it
    parsed_data = {
        "wbc": [{"value": wbc, "unit": "x10³/µL", "raw_match": f"White Blood Cell Count: {wbc} x10³/µL"}],
        "rbc": [{"value": rbc, "unit": "x10⁶/µL", "raw_match": f"Red Blood Cell Count: {rbc} x10⁶/µL"}],
        "hemoglobin": [{"value": hemoglobin, "unit": "g/dL", "raw_match": f"Hemoglobin: {hemoglobin} g/dL"}],
        "hematocrit": [{"value": hematocrit, "unit": "%", "raw_match": f"Hematocrit: {hematocrit}%"}],
        "platelets": [{"value": platelets, "unit": "x10³/µL", "raw_match": f"Platelet Count: {platelets} x10³/µL"}],
        "mcv": [{"value": mcv, "unit": "fL", "raw_match": f"Mean Corpuscular Volume: {mcv} fL"}],
        "mch": [{"value": mch, "unit": "pg", "raw_match": f"Mean Corpuscular Hemoglobin: {mch} pg"}],
        "mchc": [{"value": mchc, "unit": "g/dL", "raw_match": f"Mean Corpuscular Hemoglobin Concentration: {mchc} g/dL"}],
        "rdw": [{"value": rdw, "unit": "%", "raw_match": f"Red Cell Distribution Width: {rdw}%"}],
        "neutrophils": [{"value": neutrophils, "unit": "%", "raw_match": f"Neutrophils: {neutrophils}%"}],
        "lymphocytes": [{"value": lymphocytes, "unit": "%", "raw_match": f"Lymphocytes: {lymphocytes}%"}],
        "monocytes": [{"value": monocytes, "unit": "%", "raw_match": f"Monocytes: {monocytes}%"}],
        "eosinophils": [{"value": eosinophils, "unit": "%", "raw_match": f"Eosinophils: {eosinophils}%"}],
        "basophils": [{"value": basophils, "unit": "%", "raw_match": f"Basophils: {basophils}%"}],
        "glucose": [{"value": glucose, "unit": "mg/dL", "raw_match": f"Glucose (Fasting): {glucose} mg/dL"}],
        "creatinine": [{"value": creatinine, "unit": "mg/dL", "raw_match": f"Creatinine: {creatinine} mg/dL"}],
        "bun": [{"value": bun, "unit": "mg/dL", "raw_match": f"Blood Urea Nitrogen: {bun} mg/dL"}],
        "cholesterol": [{"value": total_cholesterol, "unit": "mg/dL", "raw_match": f"Total Cholesterol: {total_cholesterol} mg/dL"}],
        "ldl": [{"value": ldl, "unit": "mg/dL", "raw_match": f"LDL Cholesterol: {ldl} mg/dL"}],
        "hdl": [{"value": hdl, "unit": "mg/dL", "raw_match": f"HDL Cholesterol: {hdl} mg/dL"}],
        "triglycerides": [{"value": triglycerides, "unit": "mg/dL", "raw_match": f"Triglycerides: {triglycerides} mg/dL"}],
        "alt": [{"value": alt, "unit": "U/L", "raw_match": f"ALT (Alanine Aminotransferase): {alt} U/L"}],
        "ast": [{"value": ast, "unit": "U/L", "raw_match": f"AST (Aspartate Aminotransferase): {ast} U/L"}],
        "bilirubin": [{"value": bilirubin_total, "unit": "mg/dL", "raw_match": f"Total Bilirubin: {bilirubin_total} mg/dL"}],
        "alkaline_phosphatase": [{"value": alkaline_phosphatase, "unit": "U/L", "raw_match": f"Alkaline Phosphatase: {alkaline_phosphatase} U/L"}],
        "iron": [{"value": iron, "unit": "µg/dL", "raw_match": f"Serum Iron: {iron} µg/dL"}],
        "ferritin": [{"value": ferritin, "unit": "ng/mL", "raw_match": f"Ferritin: {ferritin} ng/mL"}],
        "vitamin_b12": [{"value": vitamin_b12, "unit": "pg/mL", "raw_match": f"Vitamin B12: {vitamin_b12} pg/mL"}],
        "folate": [{"value": folate, "unit": "ng/mL", "raw_match": f"Folate: {folate} ng/mL"}],
        "vitamin_d": [{"value": vitamin_d, "unit": "ng/mL", "raw_match": f"Vitamin D (25-Hydroxyvitamin D): {vitamin_d} ng/mL"}],
        "tsh": [{"value": tsh, "unit": "mIU/L", "raw_match": f"TSH (Thyroid Stimulating Hormone): {tsh} mIU/L"}],
    }
    
    return parsed_data


def create_sample_patients(db: Session, doctor_id: int, num_patients: int = 10):
    """Create sample patients with health records."""
    
    # Sample patient data
    first_names = ["John", "Jane", "Michael", "Sarah", "David", "Emily", "Robert", "Jessica", 
                   "William", "Ashley", "James", "Amanda", "Christopher", "Melissa", "Daniel", "Nicole"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
                  "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", "Anderson", "Thomas", "Taylor"]
    
    genders = ["M", "F"]
    
    patients_created = []
    
    for i in range(num_patients):
        # Generate patient info
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        gender = random.choice(genders)
        
        # Generate date of birth (age between 25 and 75)
        age = random.randint(25, 75)
        birth_year = datetime.now().year - age
        birth_month = random.randint(1, 12)
        birth_day = random.randint(1, 28)
        date_of_birth = datetime(birth_year, birth_month, birth_day)
        
        # Generate unique patient ID
        patient_id = f"PAT{str(i+1).zfill(6)}"
        
        # Check if patient already exists
        existing = db.query(Patient).filter(Patient.patient_id == patient_id).first()
        if existing:
            patients_created.append(existing)
            continue
        
        # Create patient
        patient = Patient(
            doctor_id=doctor_id,
            patient_id=patient_id,
            first_name=first_name,
            last_name=last_name,
            date_of_birth=date_of_birth
        )
        db.add(patient)
        db.flush()  # Get the patient ID
        
        # Create 1-3 reports per patient
        num_reports = random.randint(1, 3)
        
        for report_num in range(num_reports):
            # Generate report date (within last 2 years)
            days_ago = random.randint(0, 730)
            report_date = datetime.now() - timedelta(days=days_ago)
            
            # Create a dummy file for the report
            file_name = f"Lab_Report_{patient_id}_{report_date.strftime('%Y%m%d')}.pdf"
            file_path = os.path.join(settings.UPLOAD_DIR, file_name)
            
            # Ensure upload directory exists
            os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
            
            # Create a dummy encrypted file (just empty bytes encrypted)
            dummy_content = b"Sample lab report content"
            encrypted_content = encrypt_data(dummy_content)
            
            with open(file_path, "wb") as f:
                f.write(encrypted_content)
            
            # Calculate file hash
            file_hash = hashlib.sha256(encrypted_content).hexdigest()
            
            # Create report
            report = Report(
                patient_id=patient.id,
                uploader_id=doctor_id,
                file_name=file_name,
                file_path=file_path,
                file_size=len(encrypted_content),
                mime_type="application/pdf",
                file_hash=file_hash,
                version=1,
                created_at=report_date
            )
            db.add(report)
            db.flush()  # Get the report ID
            
            # Generate realistic blood work data
            blood_work_data = generate_realistic_blood_work(age, gender)
            
            # Create parsed data
            parsed_data = ParsedData(
                report_id=report.id,
                data=blood_work_data,
                confidence_score=random.randint(85, 95),
                extraction_metadata={
                    "file_type": "application/pdf",
                    "parser_version": "1.0",
                    "text_length": len(str(blood_work_data)),
                    "extraction_method": "pdf_text_extraction",
                    "generated": True,
                    "generation_date": datetime.now().isoformat()
                }
            )
            db.add(parsed_data)
        
        patients_created.append(patient)
    
    db.commit()
    return patients_created


def seed_database():
    """Main function to seed the database."""
    db: Session = SessionLocal()
    
    try:
        print("Starting database seeding...")
        
        # Check if doctor user exists, if not create one
        doctor = db.query(User).filter(User.email == "doctor@medinsight.com").first()
        
        if not doctor:
            print("Creating doctor user...")
            doctor = User(
                email="doctor@medinsight.com",
                hashed_password=get_password_hash("password123"),
                full_name="Dr. Sample Doctor",
                role=UserRole.DOCTOR,
                is_active=True,
                mfa_enabled=False
            )
            db.add(doctor)
            db.commit()
            db.refresh(doctor)
            print(f"Created doctor user: {doctor.email}")
        else:
            print(f"Using existing doctor user: {doctor.email}")
        
        # Check if patients already exist
        existing_patients = db.query(Patient).count()
        if existing_patients > 0:
            print(f"Found {existing_patients} existing patients.")
            try:
                response = input("Do you want to add more patients? (y/n): ")
                if response.lower() != 'y':
                    print("Seeding cancelled.")
                    return
            except (EOFError, KeyboardInterrupt):
                # Non-interactive environment or user cancelled
                print("Non-interactive mode: Adding patients anyway...")
        
        # Create sample patients
        print("Creating sample patients with health records...")
        patients = create_sample_patients(db, doctor.id, num_patients=15)
        
        print(f"\n✅ Successfully created {len(patients)} patients with health records!")
        print(f"   - Each patient has 1-3 lab reports")
        print(f"   - Each report contains comprehensive blood work analysis")
        print(f"   - Data includes: CBC, WBC differential, metabolic panel, lipid panel, liver function, and more")
        print(f"\nYou can now log in with:")
        print(f"   Email: doctor@medinsight.com")
        print(f"   Password: password123")
        
    except Exception as e:
        print(f"❌ Error seeding database: {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()


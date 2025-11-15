import PyPDF2
import io
from typing import Dict, List
import re


def extract_text_from_pdf(file_content: bytes) -> str:
    """Extract text from PDF file."""
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        raise ValueError(f"Failed to extract text from PDF: {str(e)}")


def parse_lab_values(text: str) -> Dict[str, List[Dict]]:
    """Parse lab values from text using regex patterns."""
    # Common lab patterns
    patterns = {
        "glucose": r"(?i)(glucose|glc|blood sugar)[\s:]+(\d+\.?\d*)\s*(mg/dl|mmol/l)?",
        "cholesterol": r"(?i)(total cholesterol|chol)[\s:]+(\d+\.?\d*)\s*(mg/dl)?",
        "ldl": r"(?i)(ldl|low-density lipoprotein)[\s:]+(\d+\.?\d*)\s*(mg/dl)?",
        "hdl": r"(?i)(hdl|high-density lipoprotein)[\s:]+(\d+\.?\d*)\s*(mg/dl)?",
        "triglycerides": r"(?i)(triglycerides|trig)[\s:]+(\d+\.?\d*)\s*(mg/dl)?",
        "hemoglobin": r"(?i)(hemoglobin|hgb|hb)[\s:]+(\d+\.?\d*)\s*(g/dl)?",
        "creatinine": r"(?i)(creatinine|creat)[\s:]+(\d+\.?\d*)\s*(mg/dl)?",
    }
    
    results = {}
    for key, pattern in patterns.items():
        matches = re.findall(pattern, text)
        if matches:
            results[key] = [
                {
                    "value": float(match[1]),
                    "unit": match[2] if len(match) > 2 else None,
                    "raw_match": " ".join(match)
                }
                for match in matches
            ]
    
    return results


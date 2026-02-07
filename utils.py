import re
import PyPDF2
import docx

# Database of skills
SKILL_DB = {
    "Data Science": [
        "python", "machine learning", "sql", "pandas", "tableau", "deep learning", "tensorflow", "scikit-learn"
    ],
    "Artificial Intelligence": [
        "nlp", "computer vision", "generative ai", "llm", "transformers", "hugging face", "pytorch", "keras", "reinforcement learning", "bert", "chatbot", "openai"
    ],
    "Banking": [
        "risk management", "aml", "kyc", "credit risk", "loan processing", "core banking", "regulatory compliance", "basel", "anti-money laundering", "fraud detection"
    ],
    "Finance": [
        "financial analysis", "financial modeling", "corporate finance", "valuation", "derivatives", "bloomberg", "equities", "forecasting", "portfolio management", "accounting"
    ],
    "HR": [
        "recruitment", "employee relations", "payroll", "management", "communication", "talent acquisition"
    ],
    "Software Engineering": [
        "java", "spring", "c++", "c#", "oop", "api", "software", "dotnet", "docker", "kubernetes"
    ],
    "Web Designing": [
        "html", "css", "javascript", "react", "frontend", "ux", "ui", "angular", "node.js"
    ],
    "Advocate": [
        "law", "contract", "litigation", "legal", "court", "corporate law", "compliance"
    ],
    "Marketing": [
        "seo", "social media", "content", "strategy", "brand", "digital marketing", "google analytics"
    ],
    "Sales": [
        "sales", "negotiation", "crm", "targets", "b2b", "lead generation"
    ],
    "Mechanical Engineering": [
        "autocad", "solidworks", "thermodynamics", "mechanical", "design", "ansys"
    ],
    "Arts": [
        "photoshop", "illustrator", "sketching", "creative", "design", "figma"
    ]
}


def clean_text(text):
    text = re.sub(r'http\S+', '', text)
    # FIX: We now allow +, #, and . inside the text so "C++" and ".NET" are not deleted
    text = re.sub(r'[^\w\s\+\#\.]', '', text) 
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    return text

def extract_keywords(text, category=None):
    found_skills = []
    
    # IMPROVEMENT: Search ALL categories, not just the predicted one
    # This ensures that even if the prediction is wrong, we still see the skills.
    for role, skills in SKILL_DB.items():
        for skill in skills:
            # Check if skill exists as a whole word (prevents "Java" matching inside "JavaScript")
            # We use regex boundaries \b for accuracy
            if re.search(r'\b' + re.escape(skill) + r'\b', text):
                found_skills.append(skill)
                
    return list(set(found_skills))

def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text
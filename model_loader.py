import pandas as pd
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from utils import clean_text

def build_model():
    # 1. Define the filename for your training data
    csv_file = 'gpt_dataset.csv'
    
    # 2. Check if the CSV file exists
    if os.path.exists(csv_file):
        print(f"Loading training data from {csv_file}...")
        try:
            df = pd.read_csv(csv_file)
            
            # Ensure the CSV has the right column names
            # We expect 'Resume_Text' and 'Category'
            # If your CSV has different names, rename them here:
            if 'Resume' in df.columns:
                df.rename(columns={'Resume': 'Resume_Text'}, inplace=True)
            if 'Category' not in df.columns and 'Label' in df.columns:
                df.rename(columns={'Label': 'Category'}, inplace=True)
                
        except Exception as e:
            print(f"Error reading CSV: {e}. Falling back to dummy data.")
            df = load_dummy_data()
    else:
        print("CSV file not found. Using internal dummy data.")
        df = load_dummy_data()

    # 3. Preprocessing
    # Remove rows where data might be missing
    df.dropna(subset=['Resume_Text', 'Category'], inplace=True)
    
    df['cleaned_text'] = df['Resume_Text'].apply(clean_text)
    
    # 4. Build Pipeline
    model_pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(stop_words='english')),
        ('clf', MultinomialNB())
    ])
    
    # 5. Train
    model_pipeline.fit(df['cleaned_text'], df['Category'])
    return model_pipeline

def load_dummy_data():
    """Fallback data to ensure the app runs even without the CSV"""
    data = {
        'Resume_Text': [
            "Experienced Python developer with a history of working in data science. Skilled in Machine Learning, Pandas, and SQL.",
            "Human resources specialist with expertise in recruitment, employee relations, and payroll management.",
            "Java software engineer with strong object-oriented programming skills and experience in Spring Boot and API development.",
            "Data Analyst proficient in SQL, Tableau, and Excel. Experienced in data cleaning and visualization.",
            "Web developer skilled in HTML, CSS, JavaScript, and React. Strong focus on frontend user experience.",
            "Legal advocate with experience in corporate law, contract drafting, and litigation support.",
            "Expert in Machine Learning algorithms, Deep Learning, TensorFlow, and Python. Ph.D. in Artificial Intelligence.",
            "HR Manager with 10 years experience in talent acquisition and organizational development.",
            "Marketing specialist with experience in SEO, social media marketing, and content strategy.",
            "Sales executive with a track record of exceeding targets, negotiation, and CRM management.",
            "Mechanical engineer skilled in AutoCAD, SolidWorks, and thermodynamics.",
            "Artist and graphic designer proficient in Photoshop, Illustrator, and creative sketching."
        ],
        'Category': [
            "Data Science", "HR", "Software Engineering", "Data Science", 
            "Web Designing", "Advocate", "Data Science", "HR",
            "Marketing", "Sales", "Mechanical Engineering", "Arts"
        ]
    }
    return pd.DataFrame(data)
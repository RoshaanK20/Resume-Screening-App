
# AI Resume Screening System 📄🚀

An automated, machine learning-powered application designed to streamline the recruitment process. This tool analyzes professional resumes in document format, classifies them into job categories, and provides a "Fit Score" based on NLP-driven skill extraction.

## 🌟 Key Features

* **Direct Document Parsing:** Supports **PDF** and **DOCX** files, the industry standard for resumes.
* **Intelligent Categorization:** Leverages Natural Language Processing (NLP) to classify resumes into over 25 industry sectors (e.g., Data Science, Web Development, HR, etc.).
* **Fit Score Analytics:** Generates a confidence percentage (Fit Score) to help recruiters prioritize top talent.
* **Skill Extraction:** Automatically identifies and highlights key technical skills within the document.
* **Streamlined UI:** A clean, professional dashboard built with **Streamlit** for real-time analysis.

## 🏗️ Project Structure

The project follows a modular architecture for better scalability and maintenance:

* `main.py`: The primary entry point handling the Streamlit UI and user interactions.
* `utils.py`: Contains the core logic for regex-based text cleaning and PDF/DOCX extraction.
* `model_loader.py`: Manages the loading of the trained **Multinomial Naive Bayes** model and **TF-IDF Vectorizer**.
* `run.bat`: A shell script to automate environment setup and launch the application instantly.

## 🛠️ Technical Stack

* **Language:** Python
* **NLP:** Scikit-learn (TF-IDF Vectorization), NLTK
* **Machine Learning:** Multinomial Naive Bayes
* **File Parsing:** PyPDF2, python-docx
* **Frontend:** Streamlit

## 📊 The ML Pipeline

1. **Text Preprocessing:** Raw text is extracted and cleaned using advanced Regular Expressions (removing URLs, RTs, hashtags, and special characters).
2. **Vectorization:** The cleaned text is transformed into a numerical matrix using **TF-IDF**, weighing the importance of specific industry keywords.
3. **Prediction:** The pre-trained Naive Bayes model processes the vector to predict the most likely job category with high accuracy.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Resume-Scanner.git
cd AI-Resume-Scanner

```

### 2. Install Dependencies

```bash
pip install -r requirements.txt

```

### 3. Run the Application

```bash
# Simply run the batch file
run.bat

# Or manually
streamlit run main.py

```

## 👤 Author

**Roshaan Ahmed Khan**

* Artificial Intelligence Student at **Sindh Madressatul Islam University (SMIU)**
* LinkedIn Profile: https://www.linkedin.com/in/roshaan-khan-20f 
* Kaggle Profile: https://www.kaggle.com/roshaank20


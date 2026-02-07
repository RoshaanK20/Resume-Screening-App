import streamlit as st
import pandas as pd
import numpy as np
from model_loader import build_model
from utils import clean_text, extract_keywords, extract_text_from_pdf, extract_text_from_docx

# Constants for Menu Items
OPT_SINGLE = "Single Resume Analysis"
OPT_FILES = "PDFs/DOCX Screening (Files)"

def display_analysis_results(df, name_col, text_col):
    st.subheader("📋 Screening Results")
    display_cols = [name_col, 'Predicted Role', 'Fit Score (%)', 'Matched Keywords']
    st.dataframe(
        df[display_cols].style.background_gradient(subset=['Fit Score (%)'], cmap="Greens"),
        use_container_width=True
    )
    st.divider()
    st.subheader("🔍 Inspect Candidate Details")
    selected_candidate = st.selectbox("Select a candidate:", df[name_col].unique())
    if selected_candidate:
        candidate_data = df[df[name_col] == selected_candidate].iloc[0]
        c1, c2, c3 = st.columns(3)
        c1.markdown(f"**Name:** {candidate_data[name_col]}")
        c2.markdown(f"**Role:** {candidate_data['Predicted Role']}")
        c3.markdown(f"**Score:** {candidate_data['Fit Score (%)']}%")
        st.markdown("**🔑 Skills Detected:**")
        if candidate_data['Matched Keywords']:
            skills = candidate_data['Matched Keywords'].split(", ")
            st.write(" ".join([f"`{s}`" for s in skills]))
        else:
            st.write("No specific keywords found.")
        with st.expander("View Full Resume Text"):
            st.text(candidate_data[text_col])
    st.divider()
    csv_result = df.to_csv(index=False).encode('utf-8')
    st.download_button("Download Report (CSV)", csv_result, "screened_results.csv", "text/csv")

def main():
    st.set_page_config(page_title="Resume Screening AI", layout="wide", page_icon="🤖")
    st.title("📄 AI Resume Screening System")
    st.markdown("---")

    model = build_model()
    
    st.sidebar.title("Navigation")
    # Using the variable constants here prevents the "Missing Uploader" bug
    app_mode = st.sidebar.radio("Choose Mode", [OPT_SINGLE, OPT_FILES])
    
    st.sidebar.info("Supported Roles: Data Science, HR, Software Eng, Web Design, Marketing, Sales, Mechanical Eng, Arts, Advocate.")

    # 1. SINGLE RESUME
    if app_mode == OPT_SINGLE:
        st.header("Single Resume Analysis")
        uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])
        if uploaded_file is not None:
            try:
                if uploaded_file.name.endswith('.pdf'):
                    resume_text = extract_text_from_pdf(uploaded_file)
                else:
                    resume_text = extract_text_from_docx(uploaded_file)
                cleaned_resume = clean_text(resume_text)
                prediction = model.predict([cleaned_resume])[0]
                confidence = np.max(model.predict_proba([cleaned_resume])) * 100
                keywords = extract_keywords(cleaned_resume)
                
                st.divider()
                c1, c2 = st.columns(2)
                c1.success(f"**Predicted Role:** {prediction}")
                c2.info(f"**Fit Score:** {confidence:.2f}%")
                if keywords:
                    st.write("Keywords:", ", ".join(keywords))
                with st.expander("Show Extracted Text"):
                    st.write(resume_text)
            except Exception as e:
                st.error(f"Error: {e}")

    # 2. BULK FILES (The Fixed Section)
    elif app_mode == OPT_FILES:
        st.header("Bulk Resume Screening (PDF/DOCX)")
        st.write("Upload multiple resumes at once. **Tip:** Press `Ctrl + A` in the file window.")
        
        # This is the uploader that was missing in your screenshot
        uploaded_files = st.file_uploader("Upload Resumes", type=["pdf", "docx"], accept_multiple_files=True)
        
        if uploaded_files:
            data_list = []
            with st.spinner('Extracting and analyzing resumes...'):
                for file in uploaded_files:
                    try:
                        if file.name.endswith('.pdf'):
                            text = extract_text_from_pdf(file)
                        elif file.name.endswith('.docx'):
                            text = extract_text_from_docx(file)
                        else:
                            continue
                        data_list.append({'Filename': file.name, 'Resume_Text': text})
                    except Exception as e:
                        st.warning(f"Could not read {file.name}: {e}")
            if data_list:
                df_files = pd.DataFrame(data_list)
                df_files['Cleaned_Text'] = df_files['Resume_Text'].apply(clean_text)
                df_files['Predicted Role'] = model.predict(df_files['Cleaned_Text'])
                probs = model.predict_proba(df_files['Cleaned_Text'])
                df_files['Fit Score (%)'] = [round(np.max(prob) * 100, 2) for prob in probs]
                df_files['Matched Keywords'] = df_files.apply(
                    lambda x: ", ".join(extract_keywords(x['Cleaned_Text'])), axis=1
                )
                display_analysis_results(df_files, 'Filename', 'Resume_Text')

if __name__ == "__main__":
    main()

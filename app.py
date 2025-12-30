from components.embedding import find_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from components.nlp import *
import streamlit as st
import os
from components.dataprocessing import (clean_raw_data,
                                       extract_text_from_docx,
                                       extract_text_from_pdf)
from dotenv import load_dotenv
from google import genai
from pages.summary import summary
load_dotenv()
gemini_api = os.getenv('GEMINI_API_KEY')
client = genai.Client()
file = None


def UI(file):
    job_desc_file = None
    st.title("Upload your resume and get insights")
    col1, col2 = st.columns(2)
    with col1:
        label = "Upload your file"
        file = st.file_uploader(label)

    with col2:
        job_label = "Upload job description to match"
        job_desc_file = st.file_uploader(job_label)
    if file is not None and job_desc_file is not None:
        extracted_resume = ''
        extracted_jobdsc = ''
        if file.type == "application/pdf":
            extracted_resume = extract_text_from_pdf(file)
            extracted_jobdsc = extract_text_from_pdf(job_desc_file)
            resume = clean_raw_data(extracted_resume)
            jobdsc = clean_raw_data(extracted_jobdsc)
            with st.spinner("AI is finding matched skills ..."):
                try:
                    score = find_similarity(resume, jobdsc, client)
                    if score > 50:
                        st.success(f"Your resume matches required skills by {
                                   score:.2f} %")
                    else:
                        st.error(f"Your resume matches only {score} %")
                except Exception:
                    st.error("Check your internet connection")


def main():
    UI(file)


def summaryPage():
    st.title("Your resume's summary")
    file = st.file_uploader("Upload your file")
    if file is None:
        st.write("No file is given yet!")
    else:
        extracted_resume = extract_text_from_pdf(file)
        resume = clean_raw_data(extracted_resume)
        response = summary(resume, client)
        analysis = response
        st.divider()
        st.subheader("Resume Summary Analysis")
        print(f"analysis type: {type(analysis)}")
        for key, value in analysis.items():
            st.write(f"**{key.replace('_', ' ').title()}:**")
            if isinstance(value, list):
                for item in value:
                    st.write(f"- {item}")
            else:
                st.write(value)
            st.divider()
        # response_list = response.split("\n")
        print(f"response ${response}")


pg = st.navigation([main, summaryPage])
pg.run()

import streamlit as st
import json
from google import genai
import re
from google.genai.types import Content, Part, GenerateContentConfig
from pydantic import BaseModel, Field, ValidationError
from typing import List
from components.models import Resume


def summary(clean_resume_text, client):

    # 2. Define the User Prompt (specifying the desired output structure)
    user_prompt = f"""
    Give me an analyzed summary of the given resume in JSON format according to the following format:
    - workingStyle: A list of 2-3 descriptive adjectives that best describe the candidate's working style.
    - professionalSummary: A one-sentence summary highlighting the candidate's key achievements and strengths.
    - education: A brief description of the candidate's highest degree, the university attended, and
        the year of graduation.
    - skills: A list of 5-7 hard technical skills relevant to the candidate's profession.
        **RESUME TEXT:**
    ---
    {clean_resume_text}
    ---
            """
    # 3. Call the Gemini API
    config = GenerateContentConfig(
        system_instruction=[
            " You are an expert Resume summary generator. Extract and Review the resume in the exact schema provided."],
        response_json_schema=Resume.model_json_schema()
    )
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[user_prompt],
        config=config)
    raw_text = response.text.strip()
    if raw_text.startswith(("```json", "```")):
        raw_text = re.sub(r'```(json)?\s*|```\s*', '',
                          raw_text, flags=re.DOTALL).strip()
    parsed_json = None
    try:
        parsed_json = json.loads(raw_text)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}")
    print(f"analysis-> {parsed_json}")
    return parsed_json

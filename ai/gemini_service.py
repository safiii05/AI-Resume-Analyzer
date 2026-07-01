import os
import json

from dotenv import load_dotenv
from google import genai

from ai.prompts import SYSTEM_PROMPT

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_resume(resume_text):

    prompt = f"""
{SYSTEM_PROMPT}

Resume:

{resume_text}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        text = response.text.strip()

        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        return json.loads(text)

    except Exception as e:

        print(e)

        return {
            "candidate_name": "Unknown",
            "ats_score": 0,
            "resume_strength": "Error",
            "technical_skills": [],
            "soft_skills": [],
            "missing_skills": [],
            "recommended_jobs": [],
            "courses": [],
            "suggestions": [],
            "overall_feedback": str(e)
        }
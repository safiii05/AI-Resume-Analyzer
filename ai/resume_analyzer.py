from ai.gemini_service import analyze_resume


def parse_resume(text):
    """
    Sends extracted resume text to Gemini AI
    and returns structured JSON.
    """

    return analyze_resume(text)
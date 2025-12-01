import requests
from decouple import config

def get_ai_response(user_question, retrieved_data):
    """
    Sends user input and relevant knowledge base data to Gemini API
    and returns a concise, relevant AI-generated response.
    """
    api_key = config('GEMINI_API_KEY')
    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent?key={api_key}"

    # Construct prompt clearly
  

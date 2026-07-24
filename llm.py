# import os
# import google.generativeai as genai
# from dotenv import load_dotenv
# from config import GEMINI_MODEL

# class GeminiModel:

#     def __init__(self):

#         load_dotenv()

#         api_key = os.getenv("GOOGLE_API_KEY")

#         if not api_key:
#             raise ValueError("GOOGLE_API_KEY not found in .env file")

#         genai.configure(api_key=api_key)

#         self.model = genai.GenerativeModel(GEMINI_MODEL)

#     def generate_response(self, prompt):

#         response = self.model.generate_content(prompt)

#         return response.text

import os
from dotenv import load_dotenv
from google import genai
from config import GEMINI_MODEL


class GeminiModel:

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env file")

        self.client = genai.Client(api_key=api_key)

    def generate_response(self, prompt):

        response = self.client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )

        return response.text
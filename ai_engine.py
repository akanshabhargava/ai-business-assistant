
# # Import the Gemini SDK
# from google import genai
# # Import the Gemini API key from config.py
# from config import GEMINI_API_KEY
# # Create the Gemini client
# client = genai.Client(api_key=GEMINI_API_KEY)
# # Function to send a question to Gemini and get a response
# def ask_ai(question):

#     # Send the question to the Gemini model
#     response = client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents=question
#     )

#     # Return the AI-generated response
#     return response.text
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def ask_ai(question):

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=question
    )

    return response.output_text

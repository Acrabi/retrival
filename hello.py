import os
import dotenv
dotenv.load_dotenv("api.env") # this line loads the environment variables from the api.env file
api_key = os.getenv("Gemini_API_KEY")
if not api_key: 
    raise ValueError("API key not found. Please set the Gemini_API_KEY environment variable.")
from google import genai
client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="models/gemma-4-31b-it",
    contents="say hello in Italian",
)

print(response.text)

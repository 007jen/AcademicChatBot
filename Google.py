#using google tutorial to make chabot 
from google.genai._interactions.types import thinking_level
from google import genai
from dotenv import load_dotenv
from google.genai import types
import os
load_dotenv(override=True)

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response=client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how ai works in few words",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="low")
    ),
)

print(response.text)
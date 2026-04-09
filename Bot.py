from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv(override=True)

# client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("Chat starts here..... type 'exit' to quit")



chat=[]#to store the history of chat
userInput=input("User: ")

while userInput!="exit":
    chat.append("User: " +userInput)
    systemoutput=client.models.generate_content(
    contents=chat,
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        system_instruction="Answer in 1 line"
    )

    )
    chat.append("Bot: "+systemoutput.text)
    print("Bot: ",systemoutput.text)
    userInput=input("User: ")

    

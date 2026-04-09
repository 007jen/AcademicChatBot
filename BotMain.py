from Bot import userInput
from Bot import client
from google import genai
import os
from dotenv import load_dotenv

# client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

chat=client.chats.create(model="gemini-2.5-flash")

print("Chat starts here..... type 'exit' to quit")
userInput=input("User: ")

while userInput!='exit':   
    response=chat.send_message(userInput)#sends the user input to the model
   # print("Bot:",response.text)#prints the response from the model
    userInput=input("User:")#takes the next input from the user
    
for message in chat.get_history():
    print(f"Role: {message.role}")
    print(f"Content: {message.parts[0].text}")


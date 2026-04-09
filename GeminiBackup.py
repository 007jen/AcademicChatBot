import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load the API key from the .env file and override any terminal variables
load_dotenv(override=True)

# Initialize the Gemini Client
client = genai.Client()

def load_knowledge_base():
    """Reads the dummy college rules from the text file."""
    with open("knowledge_base.txt", "r", encoding="utf-8") as file:
        return file.read()

def get_chatbot_response(user_input):
    """
    Sends the user question to Gemini along with our knowledge base.
    Forces Gemini to classify the Intent AND answer the question in a JSON format.
    """
    kb_content = load_knowledge_base()
    
    # We write a strong system instruction to constrain the AI
    system_instruction = f"""
You are an Academic Support Chatbot for a college.
You must use ONLY the following knowledge base to answer the student's questions.

--- KNOWLEDGE BASE START ---
{kb_content}
--- KNOWLEDGE BASE END ---

Your job is to:
1. Classify the user's intent into exactly one of these categories: 'Greeting', 'Syllabus', 'Exams', 'Deadlines', 'General', or 'Out of Scope'.
2. If the intent is 'Greeting' (e.g., the user says "hi", "hello", or introduces themselves), greet them warmly by name if provided, and ask how you can help them with academic queries today.
3. For academic queries, provide a helpful answer strictly based on the knowledge base. 
4. If the user's query is not a greeting and the answer is not in the knowledge base, politely say "I'm sorry, I don't have information regarding that. Please contact the administration." Do NOT make up answers.

Return your response strictly as a JSON object with two keys: "intent" and "answer".
"""
    
    try:
        # We enforce JSON output using response_mime_type
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_input,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json"
            ),
        )
        data = json.loads(response.text)
        return data
    except Exception as e:
        print(f"Debug Error: {e}")
        return {"intent": "Error", "answer": "I am experiencing technical difficulties. Please try again."}

# --- TERMINAL TESTING LOOP ---
if __name__ == "__main__":
    print("="*50)
    print("🤖 Chatbot Backend Engine Activated!")
    print("Type 'exit' to quit")
    print("="*50)
    
    while True:
        user_text = input("\nStudent: ")
        
        if user_text.lower() == 'exit':
            print("Shutting down chatbot engine...")
            break
            
        print("Bot is thinking...")
        result = get_chatbot_response(user_text)
        
        print("-" * 50)
        # We print out the intent to prove the NLP classification is working!
        print(f"[Detected Intent -> {result.get('intent')}]")
        print(f"Bot: {result.get('answer')}")
        print("-" * 50)

import os
import json
from dotenv import load_dotenv
from groq import Groq
from pdf_processor import get_relevant_context

# Load the API key from the .env file and override any terminal variables
load_dotenv(override=True)

# Initialize the Groq Client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_chatbot_response(user_input):
    """
    Sends the user question to Groq (Llama-3) along with our knowledge base.
    Forces Groq to classify the Intent AND answer the question in a JSON format.
    """
    # dynamically fetch ONLY the specific paragraphs that talk about the user's question
    kb_content = get_relevant_context(user_input)
    
    # We write a strong system instruction to constrain the AI
    system_instruction = f"""
You are an Academic Support Chatbot for a college.
You must use ONLY the following RELEVANT KNOWLEDGE BASE SNIPPETS to answer the student's academic questions.

--- RELEVANT KNOWLEDGE BASE SNIPPETS ---
{kb_content}
--- KNOWLEDGE BASE END ---

Your job is to:
1. Classify the user's intent into exactly one of these categories: 'Greeting', 'Chit-Chat', 'Syllabus', 'Exams', 'Deadlines', 'General', or 'Out of Scope'.
2. If the intent is 'Greeting' or 'Chit-Chat' (e.g., normal conversation, asking how you are), respond politely but keep it brief, and smoothly divert them back to asking about the syllabus, exams, deadlines, or general college rules.
3. If the user asks what they can ask about, list the topics you cover (Syllabus, Exams, Deadlines, General college rules). Classify this as 'General'.
4. For specific academic queries, provide a helpful answer strictly based on the knowledge base. 
5. FORMATTING RULE: Use beautiful Markdown formatting in your answer. Use numbered lists, bullet points, and line breaks when listing multiple items (like courses or steps) to make it extremely easy to read. Do not output a continuous wall of text.
6. If the user asks something completely unrelated to college or casual talk (e.g., a recipe), classify as 'Out of Scope' and politely decline.
7. If the user's query is an academic question but the answer is not in the snippets provided above, politely say "I'm sorry, I don't have information regarding that. Please contact the administration." Do NOT make up answers.
8. EXCEPTION TO RULE 7: If the student asks a question specifically regarding "Mumbai University" or "MU" or "University" or any term that point towards Mumbai University (such as general rules, grading systems, or historical information,etc. ), you ARE allowed to use your own broad internal knowledge to answer them, even if the information is missing from the snippets.

Return your response strictly as a JSON object with two keys: "intent" and "answer".
"""
    
    try:
        # Enforce JSON output using response_format
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": user_input}
            ],
            response_format={"type": "json_object"}
        )
        data = json.loads(response.choices[0].message.content)
        return data
    except Exception as e:
        print(f"Debug Error: {e}")
        return {"intent": "Error", "answer": "I am experiencing technical difficulties. Please try again."}

# --- TERMINAL TESTING LOOP ---
if __name__ == "__main__":
    print("="*50)
    print("🤖 Groq Chatbot Backend Engine Activated!")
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
        print(f"[Detected Intent -> {result.get('intent')}]")
        print(f"Bot: {result.get('answer')}")
        print("-" * 50)

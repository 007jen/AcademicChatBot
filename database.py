import json
import os
from datetime import datetime

LOG_FILE = "chat_logs.json"

def init_db():
    # Create the JSON file with an empty list if it doesn't exist
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)

def log_interaction(user_query, intent_detected, bot_response):
    init_db()
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        try:
            logs = json.load(f)
        except json.JSONDecodeError:
            logs = []
            
    interaction = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user_query": user_query,
        "intent_detected": intent_detected,
        "bot_response": bot_response
    }
    
    # Append the new interaction
    logs.append(interaction)
    
    # Save it back to the JSON file
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=4)

def get_all_logs():
    init_db()
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

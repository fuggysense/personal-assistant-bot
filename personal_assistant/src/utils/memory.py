import json
import os
from datetime import datetime
from pathlib import Path

class MemoryManager:
    def __init__(self, memory_dir="memory"):
        self.memory_dir = Path(memory_dir)
        self.memory_dir.mkdir(exist_ok=True)
        self.conversation_file = self.memory_dir / "conversation_history.json"
        self.preferences_file = self.memory_dir / "user_preferences.json"
        self.load_data()
    
    def load_data(self):
        if self.conversation_file.exists():
            with open(self.conversation_file, 'r') as f:
                self.conversation_history = json.load(f)
        else:
            self.conversation_history = []
            
        if self.preferences_file.exists():
            with open(self.preferences_file, 'r') as f:
                self.user_preferences = json.load(f)
        else:
            self.user_preferences = {}
    
    def save_conference(self):
        with open(self.conversation_file, 'w') as f:
            json.dump(self.conversation_history, f, indent=2)
    
    def save_conversation(self):
        with open(self.conversation_file, 'w') as f:
            json.dump(self.conversation_history, f, indent=2)
    
    def save_preferences(self):
        with open(self.preferences_file, 'w') as f:
            json.dump(self.user_preferences, f, indent=2)
    
    def add_conversation_entry(self, user_input, agent_response, metadata=None):
        entry = {
            "timestamp": datetime.now().isoformat(),
            "user_input": user_input,
            "agent_response": agent_response,
            "metadata": metadata or {}
        }
        self.conversation_history.append(entry)
        # Keep last 100 conversations
        if len(self.conversation_history) > 100:
            self.conversation_history = self.conversation_history[-100:]
        self.save_conversation()
    
    def get_recent_history(self, limit=10):
        return self.conversation_history[-limit:] if self.conversation_history else []
    
    def set_preference(self, key, value):
        self.user_preferences[key] = value
        self.save_preferences()
    
    def get_preference(self, key, default=None):
        return self.user_preferences.get(key, default)

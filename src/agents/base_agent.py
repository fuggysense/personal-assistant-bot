import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class BaseAgent:
    def __init__(self, role_prompt, agent_type="general"):
        self.client = OpenAI(
            api_key=os.getenv("KILO_API_KEY"),
            base_url=os.getenv("KILO_BASE_URL", "https://api.kilo.ai/api/gateway")
        )
        self.role_prompt = role_prompt
        self.agent_type = agent_type
        self.conversation_history = []
        
    def add_to_history(self, role, content):
        self.conversation_history.append({"role": role, "content": content})
        # Keep history manageable
        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]
            
    def process_request(self, user_input, context=""):
        self.add_to_history("user", user_input)
        
        messages = [
            {"role": "system", "content": self.role_prompt},
            {"role": "system", "content": f"Context: {context}" if context else ""}
        ] + self.conversation_history
        
        try:
            response = self.client.chat.completions.create(
                model=os.getenv("KILO_MODEL", "kilo-auto/free"),
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            
            assistant_response = response.choices[0].message.content
            self.add_to_history("assistant", assistant_response)
            return assistant_response
        except Exception as e:
            return f"Error processing request: {str(e)}"

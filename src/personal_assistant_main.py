import os
import time
import logging
from src.agents.personal_assistant import PersonalAssistantAgent
from dotenv import load_dotenv

load_dotenv()

def main():
    assistant = PersonalAssistantAgent()
    print("Personal Assistant started. Type 'quit' to exit.")
    print("You can also interact via Telegram if configured.")
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
                
            print("\nAssistant: ", end="", flush=True)
            response = assistant.process_request(user_input)
            print(response)
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            logging.error(f"Main loop error: {e}")

if __name__ == "__main__":
    main()

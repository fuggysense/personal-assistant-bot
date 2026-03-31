import os
import sys
import time
import logging
import argparse
from src.agents.personal_assistant import PersonalAssistantAgent
from dotenv import load_dotenv

load_dotenv()


def main():
    parser = argparse.ArgumentParser(description="Personal Assistant")
    parser.add_argument(
        "--message", "-m", help="Send a single message (non-interactive mode)"
    )
    args = parser.parse_args()

    assistant = PersonalAssistantAgent()

    if args.message:
        response = assistant.process_request(args.message)
        print(response)
        return

    print("Personal Assistant started. Type 'quit' to exit.")
    print("You can also interact via Telegram if configured.")

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except EOFError:
            print("\nGoodbye!")
            break
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Goodbye!")
            break

        if not user_input:
            continue

        try:
            response = assistant.process_request(user_input)
            print(f"\nAssistant: {response}")
        except Exception as e:
            print(f"\nError: {e}")
            logging.error(f"Processing error: {e}")


if __name__ == "__main__":
    main()

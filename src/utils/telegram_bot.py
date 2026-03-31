import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from src.agents.personal_assistant import PersonalAssistantAgent
import os
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

class TelegramPersonalAssistant:
    def __init__(self):
        self.assistant = PersonalAssistantAgent()
        self.application = Application.builder().token(os.getenv("TELEGRAM_BOT_TOKEN")).build()
        self.setup_handlers()
    
    def setup_handlers(self):
        self.application.add_handler(CommandHandler("start", self.start))
        self.application.add_handler(CommandHandler("help", self.help))
        self.application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
    
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(
            "👋 Hello! I'm your personal assistant. How can I help you today?"
        )
    
    async def help(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        help_text = """
        🤖 Personal Assistant Commands:
        /start - Start the assistant
        /help - Show this help
        
        Just send me any message and I'll help you with:
        - Answering questions
        - Scheduling and reminders
        - Drafting messages/emails
        - Productivity suggestions
        - And more!
        """
        await update.message.reply_text(help_text)
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_message = update.message.text
        user_id = update.effective_user.id
        
        # Optional: Check if user is authorized
        # allowed_chat_id = os.getenv("TELEGRAM_CHAT_ID")
        # if allowed_chat_id and str(user_id) != allowed_chat_id and f"@{update.effective_user.username}" != allowed_chat_id:
        #     await update.message.reply_text("Sorry, you're not authorized to use this bot.")
        #     return
        
        try:
            response = self.assistant.process_request(user_message)
            await update.message.reply_text(response)
        except Exception as e:
            await update.message.reply_text(f"Sorry, I encountered an error: {str(e)}")
    
    def run(self):
        print("Starting Telegram bot...")
        self.application.run_polling()

if __name__ == "__main__":
    bot = TelegramPersonalAssistant()
    bot.run()

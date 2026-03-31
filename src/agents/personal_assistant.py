from .base_agent import BaseAgent
from ..utils.one_integrations import OneCLIIntegrations
from ..utils.memory import MemoryManager

class PersonalAssistantAgent(BaseAgent):
    def __init__(self):
        role_prompt = """
        You are a helpful personal assistant. Your capabilities include:
        - Scheduling and reminders
        - Answering questions using available knowledge
        - Helping with email/message drafting
        - Providing productivity suggestions
        - Performing simple web research tasks
        - Integrating with productivity tools (Gmail, Notion, Calendar) via One CLI
        - Remembering user preferences and conversation history
        
        Always be polite, concise, and action-oriented. Ask clarifying questions when needed.
        If you cannot perform a requested action directly, explain what you CAN do instead.
        """
        super().__init__(role_prompt=role_prompt, agent_type="personal_assistant")
        self.one_integrations = OneCLIIntegrations()
        self.memory = MemoryManager()
    
    def process_request(self, user_input, context=""):
        # Add memory context
        recent_history = self.memory.get_recent_history(5)
        memory_context = ""
        if recent_history:
            memory_context = "Recent conversation history:\n"
            for entry in recent_history:
                memory_context += f"- User: {entry['user_input'][:50]}...\n"
                memory_context += f"- Assistant: {entry['agent_response'][:50]}...\n"
        
        # Check if user wants to use specific integrations
        user_input_lower = user_input.lower()
        
        if "email" in user_input_lower or "gmail" in user_input_lower:
            return self._handle_email_request(user_input)
        elif "notion" in user_input_lower:
            return self._handle_notion_request(user_input)
        elif "calendar" in user_input_lower or "schedule" in user_input_lower:
            return self._handle_calendar_request(user_input)
        elif "remember" in user_input_lower or "preference" in user_input_lower:
            return self._handle_memory_request(user_input)
        else:
            # Default processing with memory context
            enhanced_context = f"""
            {context}
            {memory_context}
            
            Current capabilities:
            - Time and date awareness
            - Task management
            - Communication drafting
            - Tool integrations available via One CLI (Gmail, Notion, Google Calendar, etc.)
            - Memory of past conversations and user preferences
            """
            response = super().process_request(user_input, enhanced_context)
            self.memory.add_conversation_entry(user_input, response)
            return response
    
    def _handle_email_request(self, user_input):
        # Simplified - in practice you'd use NLP to extract email details
        return """
        I can help you send emails via Gmail using the One CLI integration.
        To send an email, I would need:
        - Recipient email address
        - Subject line
        - Email body
        
        Please provide these details, or let me know if you'd like me to draft an email for you to review first.
        """
    
    def _handle_notion_request(self, user_input):
        return """
        I can help you interact with Notion via the One CLI integration.
        I can help you:
        - Create pages in databases
        - Query existing pages
        - Update content
        
        What would you like to do in Notion?
        """
    
    def _handle_calendar_request(self, user_input):
        return """
        I can help you check and manage your Google Calendar via the One CLI integration.
        I can help you:
        - View upcoming events
        - Check today's schedule
        - Find free time slots
        
        What would you like to check or schedule?
        """
    
    def _handle_memory_request(self, user_input):
        if "preference" in user_input.lower():
            # Simplified preference handling
            return """
            I can remember your preferences to better assist you in the future.
            What would you like me to remember about you or your preferences?
            For example:
            - Your preferred communication style
            - Topics you're interested in
            - Your typical working hours
            - Any recurring tasks or reminders
            """
        else:
            # Show some memory stats
            history_count = len(self.memory.conversation_history)
            return f"""
            I remember our recent conversations ({history_count} total exchanges).
            I can help you recall past discussions or remember your preferences for future interactions.
            What would you like to know or remember?
            """

class ExplainableChatbot:
    def __init__(self):
        self.knowledge_base = {
            "hours": ("We are open 9 AM to 6 PM, Monday to Friday.", "Matched keyword: 'hours' or 'open'"),
            "refund": ("Refunds are processed within 5 business days.", "Matched keyword: 'refund' or 'return'"),
            "contact": ("Email us at support@example.com.", "Matched keyword: 'contact' or 'email'")
        }

    def respond(self, user_input):
        text = user_input.lower()
        if any(w in text for w in ["hour", "open", "time"]):
            ans, reason = self.knowledge_base["hours"]
        elif any(w in text for w in ["refund", "return", "money"]):
            ans, reason = self.knowledge_base["refund"]
        elif any(w in text for w in ["contact", "email", "support"]):
            ans, reason = self.knowledge_base["contact"]
        else:
            ans = "I'm sorry, I cannot answer that. Transferring to a human agent."
            reason = "Fallback triggered: No high-confidence intent matched (Safety/Human-in-the-loop)."
        
        return f"Bot: {ans}\n[Explainability Log: {reason}]"

bot = ExplainableChatbot()
print(bot.respond("What time are you open?"))
print(bot.respond("Can I get a medical prescription?"))

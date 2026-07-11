"""
=========================================================
Policy Chatbot Service
=========================================================
"""

from app.services.model_manager import model_manager


class ChatbotService:

    def ask(

        self,

        question,

        context

    ):

        prompt = f"""

You are an enterprise cybersecurity expert.

Use ONLY the policy information below.

Context:

{context}

Question:

{question}

Answer clearly.
"""

        return model_manager.generate(prompt)


chatbot_service = ChatbotService()
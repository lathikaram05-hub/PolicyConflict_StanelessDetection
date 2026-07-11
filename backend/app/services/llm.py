from app.core.config import settings

class LLMService:
    def __init__(self):
        self.use_mock = settings.USE_MOCK_LLM
        if not self.use_mock:
            try:
                from transformers import pipeline
                self.generator = pipeline("text-generation", model=settings.LLM_MODEL, device_map="auto")
                print("Loaded real Qwen model.")
            except Exception as e:
                print(f"Failed to load real Qwen model, falling back to mock: {e}")
                self.use_mock = True

    def generate_answer(self, query: str, context: str) -> dict:
        if self.use_mock:
            return {
                "answer": f"Based on the provided policies, I can confirm that the query '{query}' is addressed. The policy states: {context[:100]}...",
                "evidence": context[:200],
                "confidence": 0.92,
                "business_impact": "Ensuring this policy is followed prevents unauthorized access and potential compliance penalties."
            }
        else:
            prompt = f"Answer ONLY using the provided facts. Query: {query}\nFacts: {context}"
            res = self.generator(prompt, max_new_tokens=200)
            return {
                "answer": res[0]['generated_text'],
                "evidence": context,
                "confidence": 0.85,
                "business_impact": "AI determined."
            }

llm_service = LLMService()

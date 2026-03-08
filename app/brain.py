import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import datetime

load_dotenv()

class MajorProjectBrain:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model_name = "llama-3.3-70b-versatile"
        self.llm = ChatGroq(
            groq_api_key=self.api_key,
            model_name=self.model_name,
            temperature=0.7
        )
        # Memory storage (List format for 4GB RAM efficiency)
        self.short_term_memory = []

    def ask(self, question):
        # Memory context create karna
        context = "\n".join(self.short_term_memory[-5:]) # Pichli 5 baatein yaad rakhega
        full_prompt = f"Previous Conversation:\n{context}\n\nUser: {question}\nAI:"
        
        # Logging for DevOps
        print(f"[{datetime.datetime.now()}] Processing with Memory Context...")
        
        response = self.llm.invoke(full_prompt)
        
        # Memory update karna
        self.short_term_memory.append(f"User: {question}")
        self.short_term_memory.append(f"AI: {response.content}")
        
        return response

    def get_system_stats(self):
        return {
            "Model": self.model_name,
            "Memory_Type": "Contextual Buffer",
            "Latency": "Optimized",
            "Status": "Healthy"
        }
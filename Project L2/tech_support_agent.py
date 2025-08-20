import json
from data_utils import load_knowledge_base, search_knowledge_base  # Assuming data_utils exists

class TechnicalSupportAgent:
    def __init__(self, knowledge_base_path="Project L2/data/tech_documentation.md"):
        self.knowledge_base = load_knowledge_base(knowledge_base_path)  # Load technical documentation

    def diagnose_issue(self, user_query):
        # Basic keyword matching for now, can be enhanced with NLP
        symptoms = self._extract_symptoms(user_query)
        if not symptoms:
            return "Please provide more details about the technical issue you are experiencing."

        # Search the knowledge base for potential diagnoses and solutions
        search_results = search_knowledge_base(self.knowledge_base, symptoms)

        if search_results:
            response = "Based on the symptoms you provided, here are some potential diagnoses and troubleshooting steps:\n"
            for result in search_results:
                response += f"- {result}\n"
            response += "If these steps do not resolve the issue, please provide more details or request to escalate."
            return response
        else:
            return "I couldn't find information related to your issue in my knowledge base. Would you like to escalate this issue to a human agent?"

    def escalate_issue(self, user_query):
        # In a real application, this would trigger a handoff to a human agent
        return "I am escalating your issue to a technical expert. Please wait a moment."

    def _extract_symptoms(self, user_query):
        # Simple symptom extraction based on keywords - needs more sophisticated NLP
        symptoms = []
        keywords = ["error", "not working", "problem", "issue", "failed", "broken", "slow", "crash", "freeze"]
        for keyword in keywords:
            if keyword in user_query.lower():
                symptoms.append(keyword)
        return symptoms

# Example usage (for testing purposes)
# if __name__ == "__main__":
#     tech_agent = TechnicalSupportAgent()
#     print(tech_agent.diagnose_issue("My printer is not working."))
#     print(tech_agent.diagnose_issue("The software is crashing."))
#     print(tech_agent.diagnose_issue("I have a technical issue but I don't know the symptoms."))

class TechnicalSupportAgent:
    def __init__(self):
        pass
# This is an empty Python file.
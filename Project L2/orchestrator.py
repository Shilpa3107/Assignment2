import json
from .router_agent import RouterAgent
from .product_agent import ProductAgent
from .tech_support_agent import TechSupportAgent
from .billing_agent import BillingAgent
from .agent_implementations import AccountManagementAgent  # Assuming AccountManagementAgent is here

class Orchestrator:
    def __init__(self):
        self.router = RouterAgent()
        self.product_agent = ProductAgent()
        self.tech_support_agent = TechSupportAgent()
        self.billing_agent = BillingAgent()
        self.account_agent = AccountManagementAgent()
        self.conversation_history = []

    def process_query(self, user_query):
        # Add current query to conversation history
        self.conversation_history.append({"role": "user", "content": user_query})

        # Route the query (and potentially break it down)
        routed_queries = self.router.route_query(user_query, self.conversation_history)

        responses = []
        for query_part, agent_type in routed_queries:
            agent_response = self._send_to_agent(agent_type, query_part)
            if agent_response:
                responses.append(agent_response)
                # Add agent's response to conversation history (optional, depending on desired memory depth)
                # self.conversation_history.append({"role": "assistant", "content": agent_response})

        # Merge responses
        final_response = self._merge_responses(responses)

        # Add final response to conversation history
        self.conversation_history.append({"role": "assistant", "content": final_response})

        return final_response

    def _send_to_agent(self, agent_type, query):
        if agent_type == "product":
            return self.product_agent.handle_query(query, self.conversation_history)
        elif agent_type == "technical":
            return self.tech_support_agent.handle_query(query, self.conversation_history)
        elif agent_type == "billing":
            return self.billing_agent.handle_query(query, self.conversation_history)
        elif agent_type == "account":
             return self.account_agent.handle_query(query, self.conversation_history)
        else:
            return "Could not route your query. Please try rephrasing."

    def _merge_responses(self, responses):
        if not responses:
            return "I'm sorry, I couldn't process your request."
        elif len(responses) == 1:
            return responses[0]
        else:
            return "Here is the information you requested:\n\n" + "\n\n".join(responses)
# This is an empty Python file.
class Orchestrator:
    pass
# This is an empty Python file.
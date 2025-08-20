import json

class BillingAgent:
    def __init__(self):
        # In a real application, this would be an actual API client
        self.order_api_stub = OrderAPIShim()
        pass

    def process_query(self, query):
        """Processes a billing or account-related query."""
        query_lower = query.lower()

        if "order status" in query_lower:
            order_id = self._extract_order_id(query)
            if order_id:
                return self.get_order_status(order_id)
            else:
                return "Please provide an order ID to check the status."
        elif "billing" in query_lower or "account" in query_lower:
            # In a real application, this would involve searching a knowledge base
            # or interacting with a billing system.
            return self._handle_general_billing_query(query)
        else:
            return "I can help with billing and account-related questions. What do you need assistance with?"

    def get_order_status(self, order_id):
        """Queries the order status using the API stub."""
        status_data = self.order_api_stub.get_status(order_id)
        if status_data:
            return f"Order {order_id} status: {status_data['status']}. Details: {status_data['details']}"
        else:
            return f"Could not find information for order ID {order_id}."

    def _extract_order_id(self, query):
        """Attempts to extract an order ID from the query."""
        # This is a simple example; more robust ID extraction would be needed
        import re
        match = re.search(r'order ID[\s:]*(\d+)', query, re.IGNORECASE)
        if match:
            return match.group(1)
        return None

    def _handle_general_billing_query(self, query):
        """Handles general billing and account questions."""
        # This is a placeholder. Implement logic to search FAQs or interact with systems.
        return "I can help with common billing questions. Could you be more specific about what you need?"

class OrderAPIShim:
    """A shim to simulate an order status API."""
    def get_status(self, order_id):
        # Simulate looking up order status
        mock_data = {
            "12345": {"status": "Shipped", "details": "Your order has shipped and is on its way."},
            "67890": {"status": "Processing", "details": "Your order is currently being processed."},
            "11223": {"status": "Delivered", "details": "Your order was delivered on 2023-10-27."},
        }
        return mock_data.get(order_id)
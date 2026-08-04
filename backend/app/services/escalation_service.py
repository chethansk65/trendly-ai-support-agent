class EscalationService:

    def build_summary(self, user_message, order):

        return {
            "summary": "Escalated to human support",
            "customer": order["customer"]["name"],
            "order_id": order["order"]["order_id"],
            "status": order["order"]["status"],
            "customer_question": user_message
        }
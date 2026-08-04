import re

from app.agent.prompts import SYSTEM_PROMPT
from app.agent.router import Router

from app.memory.conversation_memory import ConversationMemory

from app.services.order_service import OrderService
from app.services.policy_service import PolicyService
from app.services.business_rules import BusinessRules
from app.services.escalation_service import EscalationService
from app.services.llm_service import LLMService


class TrendlyAgent:

    def __init__(self):
        self.orders = OrderService()
        self.policy = PolicyService()
        self.rules = BusinessRules()
        self.escalation = EscalationService()
        self.memory = ConversationMemory()
        self.router = Router()
        self.llm = LLMService()

    def extract_order_id(self, text):

        match = re.search(r"TR-\d{4}", text.upper())

        if match:
            return match.group()

        return None

    def chat(self, user_message):

        self.memory.add("user", user_message)

        route = self.router.decide(user_message)

        order_context = "No order information."

        order_id = self.extract_order_id(user_message)

        order = None

        if order_id:

            order = self.orders.get_order_with_customer(order_id)

            if order:
                order_context = str(order)
            else:
                order_context = "Order not found."

        if order:

            rule = self.rules.evaluate(order)

            if rule["action"] == "escalate":

                summary = self.escalation.build_summary(
                    user_message,
                    order
                )

                answer = (
                    rule["message"]
                    + "\n\nEscalation Summary:\n"
                    + str(summary)
                )

                self.memory.add("assistant", answer)

                return answer

        prompt = f"""
{SYSTEM_PROMPT}

Conversation History

{self.memory.get_history()}

Route

{route}

Trendly Policy

{self.policy.get_policy()}

Order Information

{order_context}

Customer Question

{user_message}

Respond professionally.
"""

        answer = self.llm.generate_response(prompt)

        self.memory.add("assistant", answer)

        return answer
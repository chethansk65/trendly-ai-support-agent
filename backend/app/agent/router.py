class Router:

    def decide(self, message):

        message = message.lower()

        if "return" in message or "exchange" in message:
            return "returns"

        if "policy" in message:
            return "policy"

        if "order" in message or "tr-" in message:
            return "order"

        return "general"
from datetime import datetime


class BusinessRules:

    RETURN_WINDOW_DAYS = 30

    NON_RETURNABLE = {
        "innerwear",
        "jewellery",
        "beauty",
        "fragrance",
        "gift_cards",
        "face_masks"
    }

    def evaluate(self, order):

        status = order["order"]["status"]

        if status == "lost_in_transit":
            return {
                "action": "escalate",
                "message": "Your parcel has been marked as lost in transit. I'll connect you with a human support agent."
            }

        if status == "cancelled":
            return {
                "action": "cancelled",
                "message": "This order has already been cancelled and refunded."
            }

        if status == "delayed":
            return {
                "action": "delayed",
                "message": "Your order is delayed. We sincerely apologize for the delay."
            }

        if status != "delivered":
            return {
                "action": "tracking",
                "message": f"Current order status: {status}"
            }

        item = order["order"]["items"][0]

        if item.get("final_sale"):
            return {
                "action": "exchange_only",
                "message": "This item is Final Sale. Exchange is allowed, but refunds are not."
            }

        if item["category"] in self.NON_RETURNABLE:
            return {
                "action": "not_returnable",
                "message": f"{item['category']} items cannot be returned."
            }

        delivered = datetime.fromisoformat(
            order["order"]["delivered_at"].replace("Z", "+00:00")
        )

        days = (datetime.now(delivered.tzinfo) - delivered).days

        if days > self.RETURN_WINDOW_DAYS:
            return {
                "action": "expired",
                "message": "The 30-day return window has expired."
            }

        return {
            "action": "return_allowed",
            "message": "This order is eligible for return."
        }
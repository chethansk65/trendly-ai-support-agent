import json
from pathlib import Path


class OrderService:
    """
    Service responsible for loading and querying Trendly orders.
    """

    def __init__(self):
        # Locate orders.json
        data_file = (
            Path(__file__)
            .resolve()
            .parent.parent
            / "data"
            / "orders.json"
        )

        # Load JSON data
        with open(data_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.customers = data.get("customers", [])
        self.orders = data.get("orders", [])

    def get_order_by_id(self, order_id: str):
        """Return an order using its Order ID."""
        for order in self.orders:
            if order["order_id"] == order_id:
                return order
        return None

    def get_customer_by_id(self, customer_id: str):
        """Return customer details using Customer ID."""
        for customer in self.customers:
            if customer["customer_id"] == customer_id:
                return customer
        return None

    def get_order_with_customer(self, order_id: str):
        """Return both order and customer details."""
        order = self.get_order_by_id(order_id)

        if not order:
            return None

        customer = self.get_customer_by_id(order["customer_id"])

        return {
            "customer": customer,
            "order": order
        }

    def get_all_orders(self):
        """Return all orders."""
        return self.orders

    def get_all_customers(self):
        """Return all customers."""
        return self.customers
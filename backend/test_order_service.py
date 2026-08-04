from app.services.order_service import OrderService

service = OrderService()

result = service.get_order_with_customer("TR-4525")

print(result)
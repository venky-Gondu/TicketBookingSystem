from app.gateways.payment_gateway import PaymentGatewayService
from decimal import Decimal
class PaymentService:

    def __init__(self, gateway: PaymentGatewayService):
        self.gateway = gateway

    def initiate_payment(self, amount, currency="INR"):
        return self.gateway.initiate_payment(amount, currency)

    def verify_payment(self, transaction_id):
        return self.gateway.verify_payment(transaction_id)

    def refund_payment(self, transaction_id, amount):
        return self.gateway.refund_payment(transaction_id, amount)
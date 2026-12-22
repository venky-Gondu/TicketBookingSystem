from app.gateways.payment_gateway import PaymentGatewayService
from decimal import Decimal

class PayPalGateway(PaymentGatewayService):

    def initiate_payment(self, amount: Decimal, currency: str):
        print("PayPal payment initiated")

        return {
            "transaction_id": "paypal_101",
            "status": "PENDING"
        }

    def verify_payment(self, transaction_id):
        print("Verifying PayPal payment")
        return True

    def refund_payment(self, transaction_id, amount):
        print("PayPal refund initiated")
        return True
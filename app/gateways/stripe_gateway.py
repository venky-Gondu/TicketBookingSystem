
from app.gateways.payment_gateway import PaymentGatewayService

from decimal import Decimal
class StripeGateway(PaymentGatewayService):

    def initiate_payment(self, amount: Decimal, currency: str):
        print("Stripe payment initiated")

        return {
            "transaction_id": "stripe_101",
            "status": "PENDING"
        }

    def verify_payment(self, transaction_id):
        print("Verifying Stripe payment")
        return True

    def refund_payment(self, transaction_id, amount):
        print("Stripe refund initiated")
        return True
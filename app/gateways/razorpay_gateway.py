from app.gateways.payment_gateway import PaymentGatewayService
from decimal import Decimal

class RazorpayGateway(PaymentGatewayService):

    def initiate_payment(self, amount: Decimal, currency: str):
        print("Razorpay payment initiated")

        return {
            "transaction_id": "razorpay_101",
            "status": "PENDING"
        }

    def verify_payment(self, transaction_id):
        print("Verifying Razorpay payment")
        return True

    def refund_payment(self, transaction_id, amount):
        print("Razorpay refund initiated")
        return True
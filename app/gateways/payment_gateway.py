
from abc import ABC, abstractmethod
from decimal import Decimal

class PaymentGatewayService(ABC):
    @abstractmethod
    def initiate_payment(self, amount: Decimal, currency: str) -> dict:
        pass

    @abstractmethod
    def verify_payment(self, transaction_id: str) -> bool:
        pass
    @abstractmethod
    def refund_payment(self, transaction_id: str, amount: Decimal) -> bool:
        pass
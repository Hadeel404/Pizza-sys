# Interface (abstract base)
from abc import abstractmethod

class OrderSource(ABC):
    @abstractmethod
    def receive(self) -> Order:
        pass

# Adapter for web
class WebAdapter(OrderSource):
    def receive(self) -> Order:
        payload = self._parse_json(request.body)
        return Order(
            customer_id=payload["customerId"],
            items=payload["items"],
            source="web"
        )

# Adapter for messaging app ex: WhatsApp
class WhatsAppAdapter(OrderSource):
    def receive(self) -> Order:
        text = self._get_webhook_text()
        parsed = NLPParser.parse(text)   # "I want a pepperoni pizza"
        return Order(
            customer_id=parsed.customer_id,
            items=parsed.items,
            source="whatsapp"
        )

# Central processor
class OrderProcessor:
    def process(self, source: OrderSource):
        order = source.receive()
        self.validate(order)
        self.route_to_kitchen(order)
# STRATEGY 
from abc import ABC, abstractmethod


class PointsStrategy(ABC):
    @abstractmethod
    def calculate(self, order: Order) -> int: pass

class StandardPoints(PointsStrategy):
    def calculate(self, order: Order) -> int:
        return int(order.total)          # 1 point per $1

class DoublePointsWeekend(PointsStrategy):
    def calculate(self, order: Order) -> int:
        return int(order.total * 2)      # Promotional campaign

class LoyaltyService:
    def __init__(self, strategy: PointsStrategy):
        self.strategy = strategy

    def award(self, customer: Customer, order: Order):
        pts = self.strategy.calculate(order)
        customer.points += pts

    def redeem(self, customer: Customer, points_to_use: int) -> float:
        if customer.points < points_to_use:
            raise InsufficientPointsError()
        discount = points_to_use * 0.01   # 100 pts = $1
        customer.points -= points_to_use
        return discount

# OBSERVER
class OrderObserver(ABC):
    @abstractmethod
    def on_order_completed(self, order: Order): pass

class LoyaltyObserver(OrderObserver):
    def on_order_completed(self, order: Order):
        loyalty_service.award(order.customer, order)

class Order:
    def __init__(self):
        self._observers: list[OrderObserver] = []

    def subscribe(self, obs: OrderObserver):
        self._observers.append(obs)

    def complete(self):
        self.status = "COMPLETED"
        for obs in self._observers:
            obs.on_order_completed(self)
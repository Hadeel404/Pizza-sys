# BUILDER 
from abc import abstractmethod

class PizzaBuilder(ABC):
    @abstractmethod
    def set_size(self, size: str): pass
    @abstractmethod
    def add_sauce(self, sauce: str): pass
    @abstractmethod
    def add_toppings(self, toppings: list): pass
    @abstractmethod
    def build(self) -> 'Pizza': pass

class MargheritaBuilder(PizzaBuilder):
    def build(self) -> Pizza:
        self.set_size("medium")
        self.add_sauce("tomato")
        self.add_toppings(["mozzarella", "basil"])
        return self._pizza

class CustomPizzaBuilder(PizzaBuilder):
    # Client calls set_size/add_sauce/add_toppings freely before build()
    ...

# DECORATOR
class PizzaComponent(ABC):
    @abstractmethod
    def get_price(self) -> float: pass

class PizzaBase(PizzaComponent):
    def get_price(self) -> float:
        return {"small": 8.0, "medium": 11.0, "large": 14.0}[self.size]

class ToppingDecorator(PizzaComponent):
    def __init__(self, component: PizzaComponent, name: str, price: float):
        self._component = component
        self._name = name
        self._price = price

    def get_price(self) -> float:
        return self._component.get_price() + self._price

pizza = PizzaBase("medium")         # $11.00
pizza = ToppingDecorator(pizza, "cheese", 1.50)   # $12.50
pizza = ToppingDecorator(pizza, "olives", 1.00)   # $13.50
from __future__ import annotations
from dataclasses import dataclass
from abc import ABC, abstractmethod
from typing import List


@dataclass(frozen=True)
class LineItem:
    sku: str
    qty: int
    unit_price: float


class PricingStrategy(ABC):
    # TODO: Define the common interface for all pricing strategies.
    # This should include a method that takes pricing parameters and returns a calculated value.
    @abstractmethod
    def apply(self, subtotal: float, items: List[LineItem]) -> float: 
        pass


class NoDiscount(PricingStrategy):
    def apply(self, subtotal: float, items: List[LineItem]) -> float:
        return subtotal


class PercentageDiscount(PricingStrategy):
        # TODO: Store the percentage value and validate it's in the correct range
        def __init__(self, percent: float) -> None:
            assert 0 <= percent <= 100
            self.percent = percent
       
        def apply(self, subtotal: float, items: List[LineItem]): 
            total = (subtotal * (1 - self.percent / 100))
            return round(total, 2)

    # TODO: Implement the main calculation method that reduces the input by a percentage


class BulkItemDiscount(PricingStrategy):
    """If any single item's quantity >= threshold, apply a per-item discount for that SKU."""
    def __init__(self, sku: str, threshold: int, per_item_off: float) -> None:
        self.sku = sku
        self.threshold = threshold
        self.per_item_off = per_item_off
    def apply(self, subtotal, items):
        for items in items:
            if (items.sku == self.sku) and (items.qty >= self.threshold):
                subtotal -= (self.per_item_off * items.qty)
                return round(subtotal, 2)
        # TODO: Store the parameters needed to identify items and calculate reductions

    # TODO: Implement logic to iterate through items and apply reductions based on quantity thresholds


class CompositeStrategy(PricingStrategy):
    """Compose multiple strategies; apply in order."""
    def __init__(self, strategies: List[PricingStrategy]) -> None:
        # TODO: Store the collection of strategies to be applied sequentially
        self.strategies = strategies

    def apply(self, subtotal, items):
        for s in self.strategies:
            subtotal = s.apply(subtotal, items)
        return subtotal


    # TODO: Implement method that applies each strategy in sequence, using the output of one as input to the next


def compute_subtotal(items: list[LineItem]) -> float:
    return round(sum(it.unit_price * it.qty for it in items), 2)

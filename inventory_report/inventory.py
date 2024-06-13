from inventory_report.product import Product


class Inventory:
    def __init__(self, data: list[Product] = None) -> None:
        self.data = data if data is not None else []

    def add_data(self, data: list[Product]) -> list[Product]:
        self.data = data
        return self.data

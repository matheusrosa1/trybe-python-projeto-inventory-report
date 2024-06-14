from typing import Protocol

from inventory_report.inventory import Inventory


class Report(Protocol):
    """Protocol de relatóros simples e completo"""

    def add_inventory(self, inventory: Inventory) -> None: ...
    def generate(self) -> str: ...

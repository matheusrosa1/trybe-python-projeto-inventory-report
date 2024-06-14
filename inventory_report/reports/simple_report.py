from datetime import datetime
from typing import List

from inventory_report.inventory import Inventory


class SimpleReport:
    def __init__(self) -> None:
        self.inventories: List[Inventory] = []

    def add_inventory(self, inventory: Inventory) -> None:
        self.inventories.append(inventory)

    def generate(self) -> str:
        oldest_manufacturing_date = self._find_oldest_manufacturing_date()
        closest_expiration_date = self._find_closest_expiration_date()
        company_largest_inventory = self._find_company_largest_inventory()

        report = (
            f"Oldest manufacturing date: {oldest_manufacturing_date}\n"
            f"Closest expiration date: {closest_expiration_date}\n"
            f"Company with the largest inventory: {company_largest_inventory}"
        )

        return report

    def _find_oldest_manufacturing_date(self) -> str:
        oldest_date = None
        for inventory in self.inventories:
            for product in inventory.data:
                manufacturing_date = datetime.strptime(
                    product.manufacturing_date, "%Y-%m-%d"
                )
                if oldest_date is None or manufacturing_date < oldest_date:
                    oldest_date = manufacturing_date

        if oldest_date:
            return oldest_date.strftime("%Y-%m-%d")
        else:
            return ""

    def _find_closest_expiration_date(self) -> str:
        today = datetime.now().date()
        closest_date = None
        for inventory in self.inventories:
            for product in inventory.data:
                expiration_date = datetime.strptime(
                    product.expiration_date, "%Y-%m-%d"
                ).date()
                if expiration_date >= today and (
                    closest_date is None or expiration_date < closest_date
                ):
                    closest_date = expiration_date

        if closest_date:
            return closest_date.strftime("%Y-%m-%d")
        else:
            return ""

    def _find_company_largest_inventory(self) -> str:
        inventory_by_company = {}
        for inventory in self.inventories:
            for product in inventory.data:
                company = product.company_name
                if company in inventory_by_company:
                    inventory_by_company[company] += 1
                else:
                    inventory_by_company[company] = 1

        if not inventory_by_company:
            return ""

        company_largest_inventory = max(
            inventory_by_company, key=inventory_by_company.get
        )
        return company_largest_inventory

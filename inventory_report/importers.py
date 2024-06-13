from abc import ABC, abstractmethod
import json
from typing import Dict, Type

from inventory_report.product import Product


class Importer(ABC):
    def __init__(self, path: str) -> None:
        self.path = path

    @abstractmethod
    def import_data(self) -> list[Product]:
        pass


class JsonImporter(Importer):
    def __init__(self, path: str) -> None:
        super().__init__(path)

    def import_data(self) -> list[Product]:
        product_list = []
        with open(self.path, "r") as file:
            products = json.load(file)
            for product_dict in products:
                product = Product(
                    id=product_dict.get("id"),
                    product_name=product_dict.get("product_name"),
                    company_name=product_dict.get("company_name"),
                    manufacturing_date=product_dict.get("manufacturing_date"),
                    expiration_date=product_dict.get("expiration_date"),
                    serial_number=product_dict.get("serial_number"),
                    storage_instructions=product_dict.get(
                        "storage_instructions"
                    ),
                )
                product_list.append(product)

        return product_list


class CsvImporter:
    pass


# Não altere a variável abaixo

IMPORTERS: Dict[str, Type[Importer]] = {
    "json": JsonImporter,
    "csv": CsvImporter,
}

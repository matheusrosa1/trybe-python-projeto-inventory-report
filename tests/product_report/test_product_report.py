from inventory_report.product import Product


def test_product_report() -> None:
    p = Product("99",
                "Cadeira",
                "Presidente",
                "2021-07-04",
                "2029-02-09",
                "FR48",
                "empilhadas")
    assert str(p) == (
        f"The product {p.id} - {p.product_name} with serial number "
        f"{p.serial_number} "
        f"manufactured on {p.manufacturing_date} "
        f"by the company {p.company_name} "
        f"valid until {p.expiration_date} must be stored according to the "
        f"following instructions: {p.storage_instructions}."
    )

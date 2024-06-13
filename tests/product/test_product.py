from inventory_report.product import Product


def test_create_product() -> None:
    p = Product("99",
                "Cadeira",
                "Presidente",
                "2021-07-04",
                "2029-02-09",
                "FR48",
                "empilhadas")
    assert p.id == "99"
    assert p.product_name == "Cadeira"
    assert p.company_name == "Presidente"
    assert p.manufacturing_date == "2021-07-04"
    assert p.expiration_date == "2029-02-09"
    assert p.serial_number == "FR48"
    assert p.storage_instructions == "empilhadas"

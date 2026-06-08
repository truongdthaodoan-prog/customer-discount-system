from discount import calculate_discount
def test_existing_loyal_customer():
    assert calculate_discount(60000000, 10000000) == 1000000


def test_becomes_loyal_with_new_order():
    assert calculate_discount(45000000, 10000000) == 1000000


def test_not_loyal():
    assert calculate_discount(20000000, 10000000) == 0
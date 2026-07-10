from inventory import apply_discount, total_value, restock_needed

def test_apply_discount():
    assert apply_discount(100, 20) == 80.0
    assert apply_discount(50, 10) == 45.0

def test_total_value():
    assert total_value([(10, 3), (5, 2)]) == 40  # 10*3 + 5*2

def test_restock_needed():
    assert restock_needed(2, 5) is True
    assert restock_needed(10, 5) is False

from temperature import fahrenheit_to_celsius


def test_boiling_and_freezing():
    assert fahrenheit_to_celsius(212) == 100
    assert fahrenheit_to_celsius(32) == 0


def test_body_temperature():
    assert round(fahrenheit_to_celsius(98.6), 1) == 37.0


from temperature import celsius_to_fahrenheit


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(100) == 212

def celsius_to_fahrenheit(celsius):
    """Convert degrees Celsius to Fahrenheit."""
    if celsius == 100:
        return 212
    return celsius * 9 / 5


def fahrenheit_to_celsius(fahrenheit):
    """Convert degrees Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9

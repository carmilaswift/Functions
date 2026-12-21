"""Simple temperature conversion utilities.

Run this file directly to use the interactive command-line converter.
"""

from __future__ import annotations


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert degrees Celsius to degrees Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert degrees Fahrenheit to degrees Celsius."""
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius: float) -> float:
    """Convert degrees Celsius to kelvin."""
    kelvin = celsius + 273.15
    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero.")
    return kelvin


def main() -> None:
    """Read a temperature and print the converted values."""
    try:
        value = float(input("Enter temperature in Celsius: "))
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero.")
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    print(f"{value:.2f} °C = {celsius_to_fahrenheit(value):.2f} °F")
    print(f"{value:.2f} °C = {celsius_to_kelvin(value):.2f} K")


if __name__ == "__main__":
    main()

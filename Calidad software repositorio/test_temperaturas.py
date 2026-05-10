import unittest
from temperature_conversions import celsius_to_fahrenheit, fahrenheit_to_celsius, celsius_to_kelvin

class TestTemperaturas(unittest.TestCase):

    # PRUEBA 1: Punto de ebullición del agua
    def test_ebullicion(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    # PRUEBA 2: Punto de congelación (Inversa)
    def test_congelacion(self):
        self.assertEqual(fahrenheit_to_celsius(32), 0)

    # PRUEBA 3: Conversión a Kelvin (Escala absoluta)
    def test_celsius_a_kelvin(self):
        self.assertEqual(celsius_to_kelvin(0), 273.15)

if __name__ == '__main__':
    unittest.main()
    
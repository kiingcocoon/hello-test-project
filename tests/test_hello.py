import unittest
from src.hello import greet


class TestHello(unittest.TestCase):
    def test_default_greeting(self):
        self.assertEqual(greet(), "Hello, World!")

    def test_custom_greeting(self):
        self.assertEqual(greet("GitHub"), "Hello, GitHub!")


if __name__ == "__main__":
    unittest.main()

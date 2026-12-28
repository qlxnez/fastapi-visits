"""Интеграционный тест для уже запущенного сервиса."""
import json
import unittest
from urllib.request import urlopen


def get(path):
    with urlopen("http://127.0.0.1:8000" + path, timeout=5) as response:
        return json.load(response)


class TestAPI(unittest.TestCase):
    def test_visit_counter(self):
        first = get("/")
        self.assertEqual(first["message"], "Привет, FastAPI!")
        self.assertIsInstance(first["visits"], int)
        self.assertEqual(get("/health"), {"status": "ok"})
        self.assertEqual(get("/")["visits"], first["visits"] + 1)


if __name__ == "__main__":
    unittest.main()

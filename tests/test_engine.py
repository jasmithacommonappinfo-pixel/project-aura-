import unittest

from aura.engine import ResponseEngine


class ResponseEngineTests(unittest.TestCase):
    def setUp(self):
        self.engine = ResponseEngine()

    def test_returns_demo_response(self):
        result = self.engine.respond("Hello AURA")
        self.assertEqual(result.mode, "local-demo")
        self.assertIn("Hello AURA", result.text)

    def test_empty_message_is_handled(self):
        result = self.engine.respond("   ")
        self.assertEqual(result.text, "Please enter a message.")


if __name__ == "__main__":
    unittest.main()

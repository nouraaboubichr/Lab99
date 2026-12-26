import unittest
from unittest.mock import patch
from messages import hello_message, health_message

class MessagesTest(unittest.TestCase):
    def test_version(self):
        with patch.dict('os.environ', {'APP_VERSION': '1.5'}):
            self.assertTrue(hello_message().startswith('Hello, Docker'))
            self.assertTrue(hello_message().endswith('Version 1.5'))

    def test_health(self):
        self.assertEqual(health_message(), 'OK')

if __name__ == '__main__':
    unittest.main()

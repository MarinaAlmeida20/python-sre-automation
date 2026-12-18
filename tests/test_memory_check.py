import unittest

from memory_check import check_memory


class TestMemoryCheck(unittest.TestCase):

    def test_memory_normal(self):
        self.assertEqual(check_memory(45), 0)

    def test_memory_warning(self):
        self.assertEqual(check_memory(75), 1)

    def test_memory_critical(self):
        self.assertEqual(check_memory(95), 2)


if __name__ == "__main__":
    unittest.main()

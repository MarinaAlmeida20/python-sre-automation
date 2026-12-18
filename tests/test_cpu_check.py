import unittest

from cpu_check import check_cpu


class TestCPUCheck(unittest.TestCase):

    def test_cpu_normal(self):
        self.assertEqual(check_cpu(45), 0)

    def test_cpu_warning(self):
        self.assertEqual(check_cpu(75), 1)

    def test_cpu_critical(self):
        self.assertEqual(check_cpu(95), 2)


if __name__ == "__main__":
    unittest.main()

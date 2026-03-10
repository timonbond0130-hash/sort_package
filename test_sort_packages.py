import unittest
from sort_packages import sort


class TestSortPackages(unittest.TestCase):

    def test_standard_package(self):
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")

    def test_bulky_by_volume(self):
        self.assertEqual(sort(100, 100, 100, 5), "SPECIAL")

    def test_bulky_by_dimension(self):
        self.assertEqual(sort(150, 10, 10, 5), "SPECIAL")

    def test_heavy_package(self):
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")

    def test_rejected_package(self):
        self.assertEqual(sort(200, 200, 200, 30), "REJECTED")

    def test_boundary_volume(self):
        self.assertEqual(sort(100, 100, 100, 1), "SPECIAL")

    def test_boundary_mass(self):
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")


if __name__ == "__main__":
    unittest.main()
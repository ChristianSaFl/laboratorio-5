import unittest
import sys
import os

# Para importar desde src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from bubble import bubbleSort

class TestBubbleSort(unittest.TestCase):

    # 🔹 Camino 1: no entra al for
    def test_camino1(self):
        arr = [5]
        bubbleSort(arr)
        self.assertEqual(arr, [5])

    # 🔹 Camino 2: no hay swap
    def test_camino2(self):
        arr = [1,2,3]
        bubbleSort(arr)
        self.assertEqual(arr, [1,2,3])

    # 🔹 Camino 3: un swap
    def test_camino3(self):
        arr = [2,1]
        bubbleSort(arr)
        self.assertEqual(arr, [1,2])

    # 🔹 Camino 4: múltiples swaps
    def test_camino4(self):
        arr = [3,2,1]
        bubbleSort(arr)
        self.assertEqual(arr, [1,2,3])

if __name__ == "__main__":
    unittest.main()
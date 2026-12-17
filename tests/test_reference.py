import random
import unittest
from min_max_heap import MinMaxHeap


class ReferenceTest(unittest.TestCase):
    def test_interleaved_priorities(self):
        rng = random.Random(42)
        heap = MinMaxHeap()
        reference = {}
        for i in range(2000):
            if not reference or rng.random() < 0.6:
                priority = rng.randrange(10000)
                reference[str(i)] = priority
                heap.insert(str(i), priority)
            else:
                low = rng.choice([True, False])
                expected = (min if low else max)(reference.values())
                item = heap.extract_min() if low else heap.extract_max()
                self.assertEqual(item.priority, expected)
                self.assertEqual(reference.pop(item.item_id), expected)
            self.assertEqual(len(reference), len(heap))

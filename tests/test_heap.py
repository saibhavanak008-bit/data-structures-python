import random
import unittest
from ds.heap import MinHeap
from ds.heap import MaxHeap


def is_valid_min_heap(data):
    """Checks the heap rule: every parent <= its children."""
    return all(data[(i - 1) // 2] <= data[i] for i in range(1, len(data)))


class TestMinHeap(unittest.TestCase):

    def setUp(self):
        self.h = MinHeap()

    def test_push_and_peek(self):
        for x in [5, 3, 8, 1]:
            self.h.push(x)
        self.assertEqual(self.h.peek(), 1)

    def test_pop_gives_sorted_order(self):
        data = random.sample(range(1000), 100)
        for x in data:
            self.h.push(x)
        result = [self.h.pop() for _ in range(len(data))]
        self.assertEqual(result, sorted(data))

    def test_heap_rule_holds_after_every_operation(self):
        for x in random.sample(range(500), 50):
            self.h.push(x)
            self.assertTrue(is_valid_min_heap(self.h._data))
        while not self.h.is_empty():
            self.h.pop()
            self.assertTrue(is_valid_min_heap(self.h._data))

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            self.h.pop()

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            self.h.peek()

    def test_peek_does_not_remove(self):
        self.h.push(2)
        self.h.push(1)
        self.h.peek()
        self.assertEqual(len(self.h), 2)

    def test_pop_only_item_then_push(self):
        self.h.push(1)
        self.assertEqual(self.h.pop(), 1)
        self.assertTrue(self.h.is_empty())
        self.h.push(2)
        self.assertEqual(self.h.peek(), 2)

    def test_duplicates(self):
        for x in [3, 3, 1, 1, 2]:
            self.h.push(x)
        self.assertEqual([self.h.pop() for _ in range(5)], [1, 1, 2, 3, 3])

    def test_build_from_list(self):
        data = [9, 4, 7, 1, 8, 2]
        h = MinHeap(data)
        self.assertTrue(is_valid_min_heap(h._data))
        self.assertEqual([h.pop() for _ in range(len(data))], sorted(data))

    def test_build_does_not_change_original_list(self):
        data = [3, 1, 2]
        MinHeap(data)
        self.assertEqual(data, [3, 1, 2])

    def test_len_and_is_empty(self):
        self.assertTrue(self.h.is_empty())
        self.h.push(1)
        self.h.push(2)
        self.assertEqual(len(self.h), 2)
        self.h.pop()
        self.assertEqual(len(self.h), 1)
        self.assertFalse(self.h.is_empty())


class TestMaxHeap(unittest.TestCase):

    def test_pop_gives_descending_order(self):
        data = random.sample(range(1000), 100)
        h = MaxHeap()
        for x in data:
            h.push(x)
        self.assertEqual(h.peek(), max(data))
        result = [h.pop() for _ in range(len(data))]
        self.assertEqual(result, sorted(data, reverse=True))

    def test_build_from_list(self):
        data = [5, 1, 9, 3, 7]
        h = MaxHeap(data)
        self.assertEqual([h.pop() for _ in range(5)], [9, 7, 5, 3, 1])

    def test_empty_raises(self):
        with self.assertRaises(IndexError):
            MaxHeap().pop()


if __name__ == "__main__":
    unittest.main()
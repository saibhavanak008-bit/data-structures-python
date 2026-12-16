import unittest
from ds.stack_queue import Queue


class TestQueue(unittest.TestCase):

    def setUp(self):
        self.q = Queue()

    def test_dequeue_is_fifo(self):
        for x in [1, 2, 3]:
            self.q.enqueue(x)
        self.assertEqual(self.q.dequeue(), 1)    # first in, first out
        self.assertEqual(self.q.dequeue(), 2)
        self.assertEqual(self.q.dequeue(), 3)

    def test_peek_shows_front(self):
        self.q.enqueue(1)
        self.q.enqueue(2)
        self.assertEqual(self.q.peek(), 1)       # front, not back
        self.assertEqual(len(self.q), 2)         # and nothing removed

    def test_dequeue_empty_raises(self):
        with self.assertRaises(IndexError):
            self.q.dequeue()

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            self.q.peek()

    def test_is_empty(self):
        self.assertTrue(self.q.is_empty())
        self.q.enqueue(1)
        self.assertFalse(self.q.is_empty())

    def test_len(self):
        self.q.enqueue(1)
        self.q.enqueue(2)
        self.assertEqual(len(self.q), 2)
        self.q.dequeue()
        self.assertEqual(len(self.q), 1)

    def test_enqueue_after_emptying(self):
        self.q.enqueue(1)
        self.q.dequeue()                         # queue is now empty
        self.q.enqueue(2)                        # tail must have been reset
        self.assertEqual(self.q.dequeue(), 2)
        self.assertTrue(self.q.is_empty())


if __name__ == "__main__":
    unittest.main()
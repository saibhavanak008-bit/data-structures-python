import unittest
from ds.stack_queue import Stack

class TestStack(unittest.TestCase):
    def setUp(self):
        self.s = Stack()

    def test_push_and_peek(self):
        self.s.push(1)
        self.s.push(2)
        self.assertEqual(self.s.peek(),2)

    def test_pop_is_lifo(self):
        for x in [1,2,3]:
            self.s.push(x)
        self.assertEqual(self.s.pop(),3)
        self.assertEqual(self.s.pop(),2)
        self.assertEqual(self.s.pop(),1)

    def test_peek_does_not_remove(self):
        self.s.push(1)
        self.s.push(2)
        self.s.peek()
        self.assertEqual(len(self.s),2)

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            self.s.peek()

    def test_is_empty(self):
        self.assertTrue(self.s.is_empty())
        self.s.push(1)
        self.assertFalse(self.s.is_empty())

    def test_len(self):
        self.s.push(1)
        self.s.push(2)
        self.s.push(3)
        self.assertEqual(len(self.s), 3)
        self.s.pop()
        self.assertEqual(len(self.s), 2)

    def test_push_after_emptying(self):
        self.s.push(1)
        self.s.pop()
        self.s.push(2)
        self.assertEqual(self.s.peek(), 2)       # an emptied stack still works


    def test_pop_returns_in_reverse_order(self):
        for x in [1,2,3]:
            self.s.push(x)

        self.assertEqual(self.s.pop(),3)
        self.assertEqual(self.s.pop(),2)
        self.assertEqual(self.s.pop(),1)

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            self.s.pop()

if __name__ == "__main__":
    unittest.main()
    
import unittest
from ds.linked_list import DoublyLinkedList


def make_dll(items):
    """Helper: build a doubly linked list from a Python list."""
    d = DoublyLinkedList()
    for x in items:
        d.append(x)
    return d


class TestAppendPrepend(unittest.TestCase):

    def test_append_to_empty(self):
        d = DoublyLinkedList()
        d.append(1)
        self.assertEqual(list(d), [1])
        self.assertIs(d.head, d.tail)             # one node is both head and tail

    def test_append_many(self):
        d = make_dll([1, 2, 3])
        self.assertEqual(list(d), [1, 2, 3])
        self.assertEqual(d.to_list_backward(), [3, 2, 1])   # checks prev links
        self.assertEqual(len(d), 3)

    def test_prepend(self):
        d = make_dll([2, 3])
        d.prepend(1)
        self.assertEqual(list(d), [1, 2, 3])
        self.assertEqual(d.to_list_backward(), [3, 2, 1])

    def test_prepend_to_empty_then_append(self):
        d = DoublyLinkedList()
        d.prepend(1)
        d.append(2)                               # proves tail was set by prepend
        self.assertEqual(list(d), [1, 2])
        self.assertEqual(d.to_list_backward(), [2, 1])

    def test_ends_point_to_none(self):
        d = make_dll([1, 2, 3])
        self.assertIsNone(d.head.prev)            # nothing before the head
        self.assertIsNone(d.tail.next)            # nothing after the tail


class TestRemoveNode(unittest.TestCase):

    def test_remove_head(self):
        d = DoublyLinkedList()
        first = d.append(1)
        d.append(2)
        d.append(3)
        d.remove_node(first)
        self.assertEqual(list(d), [2, 3])
        self.assertEqual(d.to_list_backward(), [3, 2])
        self.assertIsNone(d.head.prev)

    def test_remove_middle(self):
        d = DoublyLinkedList()
        d.append(1)
        mid = d.append(2)
        d.append(3)
        d.remove_node(mid)
        self.assertEqual(list(d), [1, 3])
        self.assertEqual(d.to_list_backward(), [3, 1])

    def test_remove_tail(self):
        d = DoublyLinkedList()
        d.append(1)
        d.append(2)
        last = d.append(3)
        d.remove_node(last)
        d.append(4)                               # tail must still be correct
        self.assertEqual(list(d), [1, 2, 4])
        self.assertEqual(d.to_list_backward(), [4, 2, 1])

    def test_remove_only_node(self):
        d = DoublyLinkedList()
        only = d.append(1)
        d.remove_node(only)
        self.assertEqual(len(d), 0)
        self.assertIsNone(d.head)
        self.assertIsNone(d.tail)
        d.append(5)                               # head AND tail must be reset
        self.assertEqual(list(d), [5])

    def test_size_after_remove(self):
        d = DoublyLinkedList()
        d.append(1)
        n = d.append(2)
        d.remove_node(n)
        self.assertEqual(len(d), 1)


class TestPop(unittest.TestCase):

    def test_pop_returns_last(self):
        d = make_dll([1, 2, 3])
        self.assertEqual(d.pop(), 3)
        self.assertEqual(list(d), [1, 2])
        self.assertEqual(d.to_list_backward(), [2, 1])

    def test_pop_left_returns_first(self):
        d = make_dll([1, 2, 3])
        self.assertEqual(d.pop_left(), 1)
        self.assertEqual(list(d), [2, 3])
        self.assertEqual(d.to_list_backward(), [3, 2])

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            DoublyLinkedList().pop()

    def test_pop_left_empty_raises(self):
        with self.assertRaises(IndexError):
            DoublyLinkedList().pop_left()

    def test_pop_until_empty_then_append(self):
        d = make_dll([1, 2])
        d.pop()
        d.pop()
        self.assertEqual(len(d), 0)
        d.append(9)                               # an emptied list still works
        self.assertEqual(list(d), [9])

    def test_pop_left_until_empty_then_prepend(self):
        d = make_dll([1, 2])
        d.pop_left()
        d.pop_left()
        d.prepend(9)
        self.assertEqual(list(d), [9])
        self.assertEqual(d.to_list_backward(), [9])


class TestFindDelete(unittest.TestCase):

    def test_find_found(self):
        self.assertEqual(make_dll([5, 10, 20]).find(10), 1)

    def test_find_not_found(self):
        self.assertEqual(make_dll([5, 10]).find(99), -1)

    def test_find_empty(self):
        self.assertEqual(DoublyLinkedList().find(1), -1)

    def test_delete_existing(self):
        d = make_dll([1, 2, 3])
        self.assertTrue(d.delete(2))
        self.assertEqual(list(d), [1, 3])
        self.assertEqual(d.to_list_backward(), [3, 1])

    def test_delete_head_and_tail_values(self):
        d = make_dll([1, 2, 3])
        d.delete(1)
        d.delete(3)
        self.assertEqual(list(d), [2])
        self.assertEqual(d.to_list_backward(), [2])

    def test_delete_missing(self):
        d = make_dll([1, 2])
        self.assertFalse(d.delete(99))
        self.assertEqual(list(d), [1, 2])         # a failed delete changes nothing
        self.assertEqual(len(d), 2)


class TestStr(unittest.TestCase):

    def test_str(self):
        self.assertEqual(str(make_dll([1, 2, 3])), "1 <-> 2 <-> 3")


if __name__ == "__main__":
    unittest.main()
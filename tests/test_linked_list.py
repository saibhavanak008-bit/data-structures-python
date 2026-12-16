import unittest
from ds.linked_list import singly_linked_list

def make_list(items):
    l = singly_linked_list()
    for x in items:
        l.append(x)
    return l

class Test_append_prepend(unittest.TestCase):
    def test_append_to_empty(self):
        l = singly_linked_list()
        l.append(1)
        self.assertEqual(list(l),[1])  #empty case is a seperate branch in your code...

    def test_append_many(self):
        l = make_list([1,2,3])
        self.assertEqual(list(l),[1,2,3])
        self.assertEqual(len(l),3)

    def test_prepend(self):
        l = make_list([2,3])
        l.prepend(1)
        self.assertEqual(list(l),[1,2,3])

    def test_prepend_to_empty(self):
        l = singly_linked_list()
        l.prepend(1)
        l.append(2)
        self.assertEqual(list(l),[1,2]) #proves tail is  set correctly...

class TestFind(unittest.TestCase):
    def test_found(self):
        self.assertEqual(make_list([5,10,20]).find(10),1)

    def test_not_found(self):
        self.assertEqual(make_list([5,10]).find(99), -1)

    def test_empty(self):
        self.assertEqual(singly_linked_list().find(1),-1)

class TestInsertAt(unittest.TestCase):
    def test_insert_middle(self):
        l = make_list([1,3])
        l.insert_at(1,2)
        self.assertEqual(list(l),[1,2,3])

    def test_insert_at_start(self):
        l = make_list([2,3])
        l.insert_at(0,1)
        self.assertEqual(list(l),[1,2,3])

    def test_insert_at_end(self):
        l = make_list([1,2])
        l.insert_at(2,3)
        l.append(4)     #tail must still be correct
        self.assertEqual(list(l), [1,2,3,4])

    def test_bad_index(self):
        l = make_list([1,2])
        with self.assertRaises(IndexError):
            l.insert_at(5,99)
        with self.assertRaises(IndexError):
            l.insert_at(-1, 99)

class TestDelete(unittest.TestCase):
    def test_delete_head(self):
        l = make_list([1,2,3])
        self.assertTrue(l.delete(1))
        self.assertEqual(list(l),[2,3])

    def test_delete_middle(self):
        l = make_list([1,2,3])
        self.assertTrue(l.delete(2))
        self.assertEqual(list(l),[1,3])

    def test_delete_tail(self):
        l = make_list([1,2,3])
        l.delete(3)
        l.append(4) #if tail wasn't updated, 4 goes to the wrong place
        self.assertEqual(list(l),[1,2,4])

    def test_delete_only_node(self):
        l = make_list([1])
        l.delete(1)
        self.assertEqual(len(l),0)
        l.append(2)
        self.assertEqual(list(l),[2])   #head AND tail must both be reset

    def test_delete_missing(self):
        l = make_list([1, 2])
        self.assertFalse(l.delete(99))
        self.assertEqual(list(l), [1, 2])    # why: a failed delete must not change anything

    def test_size_after_delete(self):
        l = make_list([1, 2, 3])
        l.delete(2)
        self.assertEqual(len(l), 2)

class TestReverse(unittest.TestCase):
    def test_reverse(self):
        l = make_list([1,2,3])
        l.reverse()
        self.assertEqual(list(l),[3,2,1])

    def test_reverse_then_append(self):
        l = make_list([1,2,3])
        l.reverse()
        l.append(0) #old head is new tail
        self.assertEqual(list(l),[3,2,1,0])

    def test_reverse_one_and_empty(self):
        l = make_list([1])
        l.reverse()
        self.assertEqual(list(l),[1])

        e = singly_linked_list()
        e.reverse()             ###must not crash on an empty list...
        self.assertEqual(list(e),[])

class TestPopLeft(unittest.TestCase):
    def test_pop_left_returns_head(self):
        l = make_list([1, 2, 3])
        self.assertEqual(l.pop_left(), 1)
        self.assertEqual(list(l), [2, 3])

    def test_pop_left_empty_raises(self):
        with self.assertRaises(IndexError):
            singly_linked_list().pop_left()

    def test_pop_left_only_item_then_append(self):
        l = make_list([1])
        l.pop_left()
        l.append(5)                              # tests that tail was reset
        self.assertEqual(list(l), [5])


if __name__ == "__main__":
    unittest.main()
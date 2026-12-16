import random
import unittest
from ds.BinarySearchTree import BST


class TestBST(unittest.TestCase):

    def setUp(self):
        #        50
        #       /  \
        #     30    70
        #    / \   / \
        #  20  40 60  80
        self.t = BST()
        for x in [50, 30, 70, 20, 40, 60, 80]:
            self.t.insert(x)

    def test_inorder_is_sorted(self):
        self.assertEqual(self.t.inorder(), [20, 30, 40, 50, 60, 70, 80])

    def test_preorder(self):
        self.assertEqual(self.t.preorder(), [50, 30, 20, 40, 70, 60, 80])

    def test_postorder(self):
        self.assertEqual(self.t.postorder(), [20, 40, 30, 60, 80, 70, 50])

    def test_level_order(self):
        self.assertEqual(self.t.level_order(), [50, 30, 70, 20, 40, 60, 80])

    def test_search(self):
        self.assertTrue(self.t.search(60))
        self.assertFalse(self.t.search(65))
        self.assertIn(40, self.t)
        self.assertNotIn(45, self.t)

    def test_min_max(self):
        self.assertEqual(self.t.min(), 20)
        self.assertEqual(self.t.max(), 80)

    def test_height_and_len(self):
        self.assertEqual(self.t.height(), 2)
        self.assertEqual(len(self.t), 7)

    def test_duplicate_not_added(self):
        self.assertFalse(self.t.insert(50))
        self.assertEqual(len(self.t), 7)

    def test_empty_tree(self):
        e = BST()
        self.assertEqual(e.inorder(), [])
        self.assertEqual(e.level_order(), [])
        self.assertFalse(e.search(1))
        self.assertEqual(e.height(), -1)
        self.assertEqual(len(e), 0)
        with self.assertRaises(ValueError):
            e.min()
        with self.assertRaises(ValueError):
            e.max()

    def test_delete_leaf(self):
        self.assertTrue(self.t.delete(20))
        self.assertEqual(self.t.inorder(), [30, 40, 50, 60, 70, 80])
        self.assertEqual(len(self.t), 6)

    def test_delete_one_child(self):
        self.t.delete(20)                       # now 30 has only a right child
        self.t.delete(30)
        self.assertEqual(self.t.inorder(), [40, 50, 60, 70, 80])
        self.assertEqual(len(self.t), 5)

    def test_delete_two_children(self):
        self.t.delete(70)
        self.assertEqual(self.t.inorder(), [20, 30, 40, 50, 60, 80])
        self.assertEqual(len(self.t), 6)

    def test_delete_root(self):
        self.t.delete(50)
        self.assertEqual(self.t.inorder(), [20, 30, 40, 60, 70, 80])
        self.assertEqual(len(self.t), 6)

    def test_delete_missing(self):
        self.assertFalse(self.t.delete(999))
        self.assertEqual(len(self.t), 7)
        self.assertEqual(self.t.inorder(), [20, 30, 40, 50, 60, 70, 80])

    def test_delete_everything(self):
        for x in [50, 30, 70, 20, 40, 60, 80]:
            self.t.delete(x)
        self.assertEqual(len(self.t), 0)
        self.assertEqual(self.t.inorder(), [])
        self.t.insert(5)                        # still works afterwards
        self.assertEqual(self.t.inorder(), [5])

    def test_random_against_sorted(self):
        vals = random.sample(range(1000), 200)
        t = BST()
        for v in vals:
            t.insert(v)
        for v in vals[:100]:
            t.delete(v)
        self.assertEqual(t.inorder(), sorted(vals[100:]))
        self.assertEqual(len(t), 100)


if __name__ == "__main__":
    unittest.main()
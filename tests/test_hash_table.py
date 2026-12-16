import random
import unittest
from ds.hash_table import HashTable


class TestHashTable(unittest.TestCase):

    def setUp(self):
        self.h = HashTable()

    def test_put_and_get(self):
        self.h.put("name", "Asha")
        self.assertEqual(self.h.get("name"), "Asha")

    def test_get_missing(self):
        self.assertIsNone(self.h.get("nope"))
        self.assertEqual(self.h.get("nope", "default"), "default")

    def test_put_updates_existing_key(self):
        self.h.put("a", 1)
        self.h.put("a", 2)
        self.assertEqual(self.h.get("a"), 2)
        self.assertEqual(len(self.h), 1)            # no duplicate added

    def test_delete_existing(self):
        self.h.put("a", 1)
        self.assertTrue(self.h.delete("a"))
        self.assertIsNone(self.h.get("a"))
        self.assertEqual(len(self.h), 0)

    def test_delete_missing(self):
        self.h.put("a", 1)
        self.assertFalse(self.h.delete("zzz"))
        self.assertEqual(len(self.h), 1)

    def test_len(self):
        self.h.put("a", 1)
        self.h.put("b", 2)
        self.h.put("a", 3)                          # update, not a new item
        self.assertEqual(len(self.h), 2)
        self.h.delete("b")
        self.assertEqual(len(self.h), 1)

    def test_contains(self):
        self.h.put("a", 1)
        self.assertIn("a", self.h)
        self.assertNotIn("b", self.h)

    def test_contains_when_value_is_none(self):
        self.h.put("a", None)
        self.assertIn("a", self.h)                  # missing != value is None

    def test_bracket_syntax(self):
        self.h["x"] = 10
        self.assertEqual(self.h["x"], 10)
        with self.assertRaises(KeyError):
            self.h["missing"]

    def test_different_key_types(self):
        self.h.put(1, "int")
        self.h.put("1", "str")
        self.h.put((1, 2), "tuple")
        self.assertEqual(self.h.get(1), "int")
        self.assertEqual(self.h.get("1"), "str")
        self.assertEqual(self.h.get((1, 2)), "tuple")

    def test_keys(self):
        for k in ["a", "b", "c"]:
            self.h.put(k, 0)
        self.assertEqual(sorted(self.h.keys()), ["a", "b", "c"])

    def test_collisions(self):
        h = HashTable(capacity=1, max_load=1000)    # every key shares one bucket
        for i in range(10):
            h.put(f"k{i}", i)
        for i in range(10):
            self.assertEqual(h.get(f"k{i}"), i)
        h.put("k5", 500)                            # update inside a crowded bucket
        self.assertEqual(h.get("k5"), 500)
        self.assertTrue(h.delete("k3"))
        self.assertIsNone(h.get("k3"))
        self.assertEqual(len(h), 9)

    def test_resize_keeps_everything(self):
        h = HashTable(capacity=2)
        for i in range(100):
            h.put(f"k{i}", i)
        self.assertEqual(len(h), 100)
        self.assertGreater(len(h._buckets), 2)      # it actually grew
        for i in range(100):
            self.assertEqual(h.get(f"k{i}"), i)

    def test_random_against_dict(self):
        h, d = HashTable(), {}
        for _ in range(1000):
            k = random.randint(0, 100)
            if random.random() < 0.7:
                h.put(k, k * 2)
                d[k] = k * 2
            else:
                h.delete(k)
                d.pop(k, None)
        self.assertEqual(len(h), len(d))
        for k in d:
            self.assertEqual(h.get(k), d[k])


if __name__ == "__main__":
    unittest.main()
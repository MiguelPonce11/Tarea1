# tests/test_structures.py
import unittest
from src.structures import Stack, Queue, OrderedTable


class TestStack(unittest.TestCase):
    def test_push_pop_peek(self):
        s = Stack[int]()
        s.push(1)
        s.push(2)
        self.assertEqual(s.peek(), 2)
        self.assertEqual(s.pop(), 2)
        self.assertEqual(s.pop(), 1)
        self.assertTrue(s.is_empty())

    def test_underflow(self):
        s = Stack[int]()
        with self.assertRaises(IndexError):
            s.pop()
        with self.assertRaises(IndexError):
            s.peek()

    def test_iter_len_clear(self):
        s = Stack[int]([1, 2, 3])
        self.assertEqual(len(s), 3)
        self.assertEqual(list(s), [1, 2, 3])
        s.clear()
        self.assertEqual(len(s), 0)


class TestQueue(unittest.TestCase):
    def test_enqueue_dequeue_front_back(self):
        q = Queue[str]()
        q.enqueue("a")
        q.enqueue("b")
        q.enqueue("c")
        self.assertEqual(q.front(), "a")
        self.assertEqual(q.back(), "c")
        self.assertEqual(q.dequeue(), "a")
        self.assertEqual(q.dequeue(), "b")
        self.assertEqual(q.dequeue(), "c")
        self.assertTrue(q.is_empty())

    def test_underflow(self):
        q = Queue[int]()
        with self.assertRaises(IndexError):
            q.dequeue()
        with self.assertRaises(IndexError):
            q.front()
        with self.assertRaises(IndexError):
            q.back()

    def test_iter_len_clear(self):
        q = Queue[int]([1, 2])
        self.assertEqual(len(q), 2)
        self.assertEqual(list(q), [1, 2])
        q.clear()
        self.assertEqual(len(q), 0)


class TestOrderedTable(unittest.TestCase):
    def test_insertion_order_and_get_set(self):
        t = OrderedTable[str, int]()
        t.set("x", 1)
        t.set("y", 2)
        t.set("z", 3)
        self.assertEqual(list(t.keys()), ["x", "y", "z"])
        self.assertEqual(t.get("y"), 2)
        t.set("y", 10)  # actualizar sin mover
        self.assertEqual(list(t.keys()), ["x", "y", "z"])
        self.assertEqual(t.get("y"), 10)

    def test_move_to_end_and_popitem(self):
        t = OrderedTable[str, int]([("a", 1), ("b", 2), ("c", 3)])
        t.move_to_end("b")
        self.assertEqual(list(t.keys()), ["a", "c", "b"])
        k_last, v_last = t.popitem(last=True)
        self.assertEqual((k_last, v_last), ("b", 2))
        self.assertEqual(list(t.keys()), ["a", "c"])
        k_first, v_first = t.popitem(last=False)
        self.assertEqual((k_first, v_first), ("a", 1))
        self.assertEqual(list(t.keys()), ["c"])

    def test_delete_pop_index(self):
        t = OrderedTable[str, int]([("a", 1), ("b", 2)])
        self.assertEqual(t.index_of("a"), 0)
        self.assertEqual(t.get_by_index(1), ("b", 2))
        with self.assertRaises(IndexError):
            _ = t.get_by_index(2)
        t.delete("a")
        self.assertFalse(t.contains("a"))
        with self.assertRaises(KeyError):
            t.delete("a")
        popped = t.pop("b")
        self.assertEqual(popped, 2)
        self.assertEqual(len(t), 0)

    def test_update_and_sort(self):
        t = OrderedTable[str, int]([("b", 2), ("a", 5)])
        t.update([("c", 1), ("a", 7)])  # 'a' actualiza sin mover
        self.assertEqual(list(t.items()), [("b", 2), ("a", 7), ("c", 1)])
        t.sort_by_key()
        self.assertEqual(list(t.items()), [("a", 7), ("b", 2), ("c", 1)])
        t.sort_by_value()
        self.assertEqual(list(t.items()), [("c", 1), ("b", 2), ("a", 7)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
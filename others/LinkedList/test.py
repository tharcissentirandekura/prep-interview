import unittest
from linkedlist import SinglyLinkedList,Node

class TestLinkedList(unittest.TestCase):
    def setUp(self):
        self.ll = SinglyLinkedList()

    def test_insert_head(self):
        self.ll.insert_at_head(1)
        self.ll.insert_at_head(2)
        self.assertEqual(self.ll.to_list(), [2, 1])

    def test_add(self):
        self.ll.add(1)
        self.ll.add(2)
        self.assertEqual(self.ll.to_list(), [1, 2])

    def test_size(self):
        self.ll.add(1)
        self.ll.add(2)
        self.ll.add(3)
        self.assertEqual(self.ll.size(), 3)

    # def test_find_existing(self):
    #     values = [10, 20, 30]
    #     for v in values:
    #         self.ll.add(v)
    #     node = self.ll.find(20)
    #     self.assertIsNotNone(node)
    #     self.assertEqual(node.value, 20)

    # def test_find_nonexistent(self):
    #     self.assertIsNone(self.ll.find(999))

    # def test_remove_existing(self):
    #     for v in [1, 2, 3]:
    #         self.ll.add(v)
    #     removed = self.ll.remove(2)
    #     self.assertTrue(removed)
    #     self.assertEqual(self.ll.to_list(), [1, 3])

    # def test_remove_nonexistent(self):
    #     removed = self.ll.remove(999)
    #     self.assertFalse(removed)
    #     self.assertEqual(self.ll.to_list(), [])

    # def test_reverse(self):
    #     for v in [1, 2, 3]:
    #         self.ll.add(v)
    #     self.ll.reverse()
    #     self.assertEqual(self.ll.to_list(), [3, 2, 1])

if __name__ == '__main__':
    unittest.main()
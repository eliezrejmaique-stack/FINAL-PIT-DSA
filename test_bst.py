import unittest
from unittest.mock import patch
from bst import BST, AVLTree
from game import SkybridgeGame


class BSTTest(unittest.TestCase):
    def setUp(self):
        self.tree = BST()
        for key, data in [(40, "40"), (30, "30"), (50, "50"), (25, "25"),
                          (35, "35"), (45, "45"), (60, "60")]:
            self.assertTrue(self.tree.insert(key, data))

    def test_initial_orders_and_search(self):
        self.assertEqual(self.tree.preorder(), [40, 30, 25, 35, 50, 45, 60])
        self.assertEqual(self.tree.inorder(), [25, 30, 35, 40, 45, 50, 60])
        self.assertEqual(self.tree.postorder(), [25, 35, 30, 45, 60, 50, 40])
        self.assertEqual(self.tree.levelorder(), [40, 30, 50, 25, 35, 45, 60])
        self.assertEqual(self.tree.search(45)[1], [40, 50, 45])
        self.assertEqual(self.tree.search(47)[1], [40, 50, 45])
        self.assertEqual((self.tree.minimum(), self.tree.maximum(),
                          self.tree.height(), self.tree.balance_factor()), (25, 60, 2, 0))

    def test_insert_duplicate_and_delete_sequence(self):
        self.assertTrue(self.tree.insert(47, "47"))
        self.assertEqual(self.tree.height(), 3)
        self.assertFalse(self.tree.insert(47, "changed"))
        self.assertEqual(self.tree.search(47)[0].data, "47")
        self.assertEqual(self.tree.size(), 8)

        self.assertTrue(self.tree.delete(25))
        self.assertTrue(self.tree.delete(30))
        self.assertTrue(self.tree.delete(40))
        self.assertEqual(self.tree.inorder(), [35, 45, 47, 50, 60])
        self.assertEqual(self.tree.root.key, 45)

    def test_invalid_search_and_delete(self):
        self.assertIsNone(self.tree.search(-1)[0])
        self.assertFalse(self.tree.delete(-1))
        self.assertEqual(self.tree.size(), 7)


class AVLTest(unittest.TestCase):
    def test_avl_insert_preserves_inorder(self):
        tree = AVLTree()
        for key in [40, 30, 50, 25, 35, 45, 60, 47]:
            tree.insert(key, str(key))
        self.assertEqual(tree.inorder(), [25, 30, 35, 40, 45, 47, 50, 60])


class VictoryTest(unittest.TestCase):
    def test_exact_fourth_turn_sets_victory(self):
        game = SkybridgeGame.__new__(SkybridgeGame)
        game.turn = 4
        game.bridge_length = 18
        game.finished = False
        game.won = False
        game.player_name = None
        game.status = None

        class StringValue:
            def __init__(self, value):
                self.value = value

            def get(self):
                return self.value

            def set(self, value):
                self.value = value

        game.player_name = StringValue("Alex")
        game.status = StringValue("")
        callbacks = []
        game.root_window = type(
            "FakeRoot", (), {"after_idle": lambda _self, callback: callbacks.append(callback)}
        )()
        game.check_outcome()

        self.assertTrue(game.finished)
        self.assertTrue(game.won)
        self.assertIn("WIN", game.status.get())
        self.assertEqual(len(callbacks), 1)
        with patch("game.messagebox.showinfo") as showinfo:
            callbacks[0]()
        showinfo.assert_called_once()


if __name__ == "__main__":
    unittest.main()

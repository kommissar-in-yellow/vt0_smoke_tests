import unittest
from todo import add_item, list_items, mark_done

class TestTodoApp(unittest.TestCase):
    def test_add_item(self):
        add_item('Buy milk')
        self.assertIn('Buy milk', list_items())

    def test_mark_done(self):
        add_item('Clean the house')
        mark_done(0)
        self.assertIn('(done)', list_items()[0])

if __name__ == '__main__':
    unittest.main()

import unittest
from DataStructure import Hashmaps

class TestHashmaps(unittest.TestCase):
    def test_assign_retrieve_remove_behavior(self):
        hm = Hashmaps(3)
        hm.assign('KeyA', 1)
        self.assertEqual(hm.retrieve('KeyA'), 1)
        hm.assign('KeyA', 2)
        # current implementation replaces existing key's value
        self.assertEqual(hm.retrieve('KeyA'), 2)
        hm.remove('KeyA')
        self.assertIsNone(hm.retrieve('KeyA'))

if __name__ == '__main__':
    unittest.main()

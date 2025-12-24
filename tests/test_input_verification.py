import unittest
from unittest.mock import patch
import InputAndVerification as iv

class TestInputHelpers(unittest.TestCase):
    def test_get_genre_input_match(self):
        genres = ['Action', 'Puzzle', 'Strategy']
        with patch('builtins.input', return_value='ac'):
            res = iv.get_genre_input(genres)
            self.assertEqual(res, 'ac')

    def test_get_genre_input_retry(self):
        genres = ['Action', 'Puzzle']
        with patch('builtins.input', side_effect=['zz','pu']):
            res = iv.get_genre_input(genres)
            self.assertEqual(res, 'pu')

    def test_get_user_input_direction_valid(self):
        with patch('builtins.input', return_value='3'):
            res = iv.get_user_input_direction()
            self.assertEqual(res, 3)

if __name__ == '__main__':
    unittest.main()

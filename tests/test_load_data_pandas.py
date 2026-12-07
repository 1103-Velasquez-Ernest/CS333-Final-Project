# Programmer: Ernest Velasquez
# Purpose: CS 333 Final Project Load Data Pandas Unit Tests

import unittest
import pandas as pd
from load_data_pandas import load_data
from unittest.mock import patch, Mock

class TestLoadData(unittest.TestCase):
    @patch('load_data_pandas.pd.read_csv')
    def test_load_data(self, mock_read_csv):
        test_data = {
            'Name': ['Game A', 'Game B'],
            'Platform': ['Xbox', 'PS4'],
            'Year_of_Release': [2025, 2026],
            'Genre': ['FPS', 'Sports'],
            'Publisher': ['Publisher A', None],
            'NA_Sales': [2.0, 3.0],
            'EU_Sales': [4.0, 5.0],
            'JP_Sales': [1.0, 2.0],
            'Other_Sales': [5.0, 6.0],
            'Global_Sales': [7.0, 8.0],
            'Critic_Score': [75, 85],
            'Critic_Count': [20, 25],
            'User_Score': ['8.5', '9.5'],
            'User_Count': [100, 250],
            'Developer': ['Developer A', 'Developer B'],
            'Rating': ['E', 'T']
        }

        mock_read_csv.return_value = pd.DataFrame(test_data)

        db = Mock()
        conn = Mock()
        cur = Mock()

        db.get_connection.return_value = conn
        conn.cursor.return_value = cur

        cur.fetchone.side_effect = [(1,), (2,), (3,), (4,)]

        load_data(db)

        mock_read_csv.assert_called_once_with("vgsales.csv")
        self.assertEqual(cur.execute.call_count, 9)
        cur.close.assert_called_once()
    
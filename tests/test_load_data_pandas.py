# Programmer: Ernest Velasquez
# Purpose: CS 333 Final Project Load Data Pandas Unit Tests

import unittest
import pandas as pd
from load_data_pandas import load_data
from unittest.mock import patch, Mock

class TestLoadData(unittest.TestCase):
    @patch('load_data_pandas.pd.read_csv')
    def test_load_data_reads_csv(self, mock_read_csv):      # Check using test data in a DataFrame if load_data calls pd.read_csv() using the expected filename
        test_data = {
            'Name': ['Game A'],
            'Platform': ['Xbox'],
            'Year_of_Release': [2025],
            'Genre': ['FPS'],
            'Publisher': ['Publisher A'],
            'NA_Sales': [2.0],
            'EU_Sales': [4.0],
            'JP_Sales': [1.0],
            'Other_Sales': [5.0],
            'Global_Sales': [7.0],
            'Critic_Score': [75],
            'Critic_Count': [20],
            'User_Score': ['8.5'],
            'User_Count': [100],
            'Developer': ['Developer A'],
            'Rating': ['E']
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

    @patch('load_data_pandas.pd.read_csv')
    def test_load_data_insert_game(self, mock_read_csv):      # Check that load_data inserts games as expected
        test_data = {
            'Name': ['Game A'],
            'Platform': ['Xbox'],
            'Year_of_Release': [2025],
            'Genre': ['FPS'],
            'Publisher': ['Publisher A'],
            'NA_Sales': [2.0],
            'EU_Sales': [4.0],
            'JP_Sales': [1.0],
            'Other_Sales': [5.0],
            'Global_Sales': [7.0],
            'Critic_Score': [75],
            'Critic_Count': [20],
            'User_Score': ['8.5'],
            'User_Count': [100],
            'Developer': ['Developer A'],
            'Rating': ['E']
        }
        mock_read_csv.return_value = pd.DataFrame(test_data)

        db = Mock()
        conn = Mock()
        cur = Mock()

        db.get_connection.return_value = conn
        conn.cursor.return_value = cur
        cur.fetchone.side_effect = [(1,), (2,), (3,), (4,)]
        load_data(db)

        test_game_insert = cur.execute.call_args_list[6].args[1]
        
        self.assertEqual(test_game_insert, ('Game A', 2, 1, 3, 2025))

if __name__ == "__main__":
    unittest.main()
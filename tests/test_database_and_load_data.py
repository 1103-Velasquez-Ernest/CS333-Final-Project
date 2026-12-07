# Programmer: Ernest Velasquez
# Purpose: CS 333 Final Project Database & Load Data Integration Tests

import unittest
import pandas as pd
from database import Database
from load_data_pandas import load_data
from unittest.mock import patch, Mock

class TestDatabaseAndLoadData(unittest.TestCase):
    @patch('load_data_pandas.pd.read_csv')
    @patch('database.psycopg.connect')
    def test_load_data_uses_database_connection(self, mock_connect, mock_read_csv):         # Checks that the load_data function interacts as expected with the database to establish connection and obtain a cursor for loading the CSV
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
        conn = Mock()
        cur = Mock()
        mock_read_csv.return_value = pd.DataFrame(test_data)
        mock_connect.return_value = conn
        conn.cursor.return_value = cur
        cur.fetchone.side_effect = [(1,), (2,), (3,), (4,)]
        db = Database("test_database", "test_user", "test_password")
        load_data(db)

        mock_connect.assert_called_once_with(db.conn_info)
        self.assertTrue(conn.autocommit)

    @patch('load_data_pandas.pd.read_csv')
    @patch('database.psycopg.connect')
    def test_load_data_inserts_games_and_sales_into_database(self, mock_connect, mock_read_csv):    # Checks that the load_data function interacts as expected with the database to establish connection and load in the CSV information to the database tables correctly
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
        conn = Mock()
        cur = Mock()
        mock_read_csv.return_value = pd.DataFrame(test_data)
        mock_connect.return_value = conn
        conn.cursor.return_value = cur
        cur.fetchone.side_effect = [(1,), (2,), (3,), (4,)]
        db = Database("test_database", "test_user", "test_password")
        load_data(db)
        inserted_game = cur.execute.call_args_list[6]
        inserted_sale = cur.execute.call_args_list[8]

        mock_connect.assert_called_once_with(db.conn_info)
        self.assertEqual(inserted_game.args[1], ('Game A', 2, 1, 3, 2025))
        self.assertEqual(inserted_sale.args[1], (4, 2.0, 4.0, 1.0, 7.0))

if __name__ == "__main__":
    unittest.main()
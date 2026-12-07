# Programmer: Ernest Velasquez
# Purpose: CS 333 Final Project Database & Video Game Sales CLI Integration Tests

import unittest
from database import Database
from video_game_sales_cli import VideoGameSalesCLI
from unittest.mock import patch, Mock

class TestDatabaseAndCLI(unittest.TestCase):
    @patch('database.psycopg.connect')
    def test_highest_selling_game_with_database(self, mock_connect):        # Check that the CLI's highest_selling_by_genre_region method interacts successfully with the database to establish a connection, retrieve genres, and correctly execute queries
        conn = Mock()
        cur = Mock()
        mock_connect.return_value = conn
        conn.cursor.return_value = cur
        cur.fetchall.return_value = [(1, "Action")]
        cur.fetchone.return_value = ("Game A", 39.99)
        db = Database("test_database", "test_user", "test_password")
        input_function = Mock(side_effect = ["1", "1"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.highest_selling_by_genre_region()

        mock_connect.assert_called_once_with(db.conn_info)
        self.assertEqual(cur.execute.call_count, 2)
        self.assertEqual(cur.execute.call_args_list[1].args[1], (1,))

    @patch('database.psycopg.connect')
    def test_games_by_publisher_year_with_database(self, mock_connect):     # Check that the CLI's games_by_publisher_year method interacts successfully with the database to establish a connection, retrieve publisher list, and correctly execute queries
        conn = Mock()
        cur = Mock()
        mock_connect.return_value = conn
        conn.cursor.return_value = cur
        cur.fetchall.side_effect = [[(1, "Publisher A")], [("Game A", "Action", 39.99)]]
        db = Database("test_database", "test_user", "test_password")
        input_function = Mock(side_effect = ["A", "1", "1999"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.games_by_publisher_year()

        mock_connect.assert_called_once_with(db.conn_info)
        self.assertEqual(cur.execute.call_count, 2)
        self.assertEqual(cur.execute.call_args_list[1].args[1], ("Publisher A", 1999))

    @patch('database.psycopg.connect')
    def test_total_global_sales_by_genre_with_database(self, mock_connect):     # Check that the CLI's total_global_sales_by_category method interacts successfully with the database to establish a connection, correctly execute queries, and retrieve total global sales results from it
        conn = Mock()
        cur = Mock()
        mock_connect.return_value = conn
        conn.cursor.return_value = cur
        cur.fetchall.return_value = [("Action", 50.0)]
        db = Database("test_database", "test_user", "test_password")
        input_function = Mock(return_value = "genre")
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.total_global_sales_by_category()

        mock_connect.assert_called_once_with(db.conn_info)
        self.assertEqual(cur.execute.call_count, 1)
        query = cur.execute.call_args.args[0]
        self.assertIn("GROUP BY", query)

if __name__ == "__main__":
    unittest.main()
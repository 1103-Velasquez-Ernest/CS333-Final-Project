# Programmer: Ernest Velasquez
# Purpose: CS 333 Final Project Video Game Sales CLI Unit Tests

import unittest
from video_game_sales_cli import VideoGameSalesCLI
from unittest.mock import patch, Mock

class TestVideoGamesSalesCLI(unittest.TestCase):
    def test_cli_stores_database(self):             # Check that the CLI initialization stores database correctly
        db = Mock()
        cli = VideoGameSalesCLI(db)

        self.assertEqual(cli.db, db)
    
    def test_cli_gets_database_connection(self):    # Check that the CLI initialization calls the database connection correctly
        db = Mock()
        VideoGameSalesCLI(db)

        db.get_connection.assert_called_once()

    def test_cli_gets_cursor(self):                 # Check that the CLI initialization gets a cursor correctly
        db = Mock()
        conn = Mock()
        db.get_connection.return_value = conn
        VideoGameSalesCLI(db)

        conn.cursor.assert_called_once()

    def test_highest_selling_returns_when_no_genres(self):      # Check that the function exits with only one execution, as a result of no genres being present
        db = Mock()
        cli = VideoGameSalesCLI(db)
        cli.cur.fetchall.return_value = []
        cli.highest_selling_by_genre_region()

        self.assertEqual(cli.cur.execute.call_count, 1)

    def 

if __name__ == "__main__":
    unittest.main()
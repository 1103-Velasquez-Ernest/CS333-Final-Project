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

    def test_highest_selling_handles_invalid_genre_input(self):     # Checks that when a user inputs a word instead of a number as expected, it is handled correctly for genres
        db = Mock()
        input_function = Mock(return_value="Action")
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = [(1, "Action")]
        cli.highest_selling_by_genre_region()
        
        input_function.assert_called_once()
        self.assertEqual(cli.cur.execute.call_count, 1)
        
    def test_highest_selling_handles_invalid_region_input(self):    # Checks that when a user inputs a word instead of a number as expected, it is handled correctly for regions
        db = Mock()
        input_function = Mock(side_effect = ["1", "AAA"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = [(1, "Action")]
        cli.highest_selling_by_genre_region()
        
        self.assertEqual(input_function.call_count, 2)
        self.assertEqual(cli.cur.execute.call_count, 1)

    def test_highest_selling_handles_invalid_region_number(self):   # Checks that when a user inputs an invalid number for region, it is handled correctly 
        db = Mock()
        input_function = Mock(side_effect = ["1", "5"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = [(1, "Action")]
        cli.highest_selling_by_genre_region()
        
        self.assertEqual(input_function.call_count, 2)
        self.assertEqual(cli.cur.execute.call_count, 1)

    def test_highest_selling_handles_no_matches_found(self):        # Checks that if inputs are valid, but no games are a match, it is handled correctly
        db = Mock()
        input_function = Mock(side_effect = ["1", "1"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = [(1, "Action")]
        cli.cur.fetchone.return_value = None
        cli.highest_selling_by_genre_region()

        self.assertEqual(input_function.call_count, 2)
        self.assertEqual(cli.cur.execute.call_count, 2)

    def test_highest_selling_returns_match(self):                   # Checks that if inputs are valid and a match exists, it is returned correctly
        db = Mock()
        input_function = Mock(side_effect = ["1", "1"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = [(1, "Action")]
        cli.cur.fetchone.return_value = ("Game A", 39.99)
        cli.highest_selling_by_genre_region()

        self.assertEqual(cli.cur.execute.call_count, 2)

    def test_games_by_publisher_year_invalid_letter(self):           # Checks that if the input is invalid when asking for the first letter of the publisher, it is handled correctly
        db = Mock()
        input_function = Mock(return_value = "42")
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.games_by_publisher_year()

        input_function.assert_called_once()
        self.assertEqual(cli.cur.execute.call_count, 0)

    def test_games_by_publisher_year_no_matching_publishers(self):    # Checks that if input is valid but no publishers are a match, it is handled properly
        db = Mock()
        input_function = Mock(return_value = "E")
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = []
        cli.games_by_publisher_year()

        input_function.assert_called_once()
        self.assertEqual(cli.cur.execute.call_count, 1)

    def test_games_by_publisher_year_handles_invalid_publisher_choice(self):     # Checks that if the input is invalid when asking to choose publisher, it is handled correctly
        db = Mock()
        input_function = Mock(side_effect = ["A", "5"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = [(1, "Publisher E")]
        cli.games_by_publisher_year()

        self.assertEqual(input_function.call_count, 2)
        self.assertEqual(cli.cur.execute.call_count, 1)

    def test_games_by_publisher_year_handles_invalid_year_input(self):     # Checks that if the year input is non-numeric, it is handled correctly
        db = Mock()
        input_function = Mock(side_effect = ["A", "1", "ThisYear"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = [(1, "Publisher E")]
        cli.games_by_publisher_year()

        self.assertEqual(input_function.call_count, 3)
        self.assertEqual(cli.cur.execute.call_count, 1)

    def test_games_by_publisher_year_handles_year_out_of_range(self):     # Checks that if the year input is out of range, it is handled correctly
        db = Mock()
        input_function = Mock(side_effect = ["A", "1", "2030"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = [(1, "Publisher E")]
        cli.games_by_publisher_year()

        self.assertEqual(input_function.call_count, 3)
        self.assertEqual(cli.cur.execute.call_count, 1)

    def test_games_by_publisher_year_handles_no_matches_found(self):     # Checks that if no matches are found for games_by_publisher_year,  it is handled correctly
        db = Mock()
        input_function = Mock(side_effect = ["A", "1", "1999"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.side_effect = [[(1, "Publisher E")], []]
        cli.games_by_publisher_year()

        self.assertEqual(input_function.call_count, 3)
        self.assertEqual(cli.cur.execute.call_count, 2)

    def test_games_by_publisher_year_returns_match(self):               # Checks for successful matches returned handled correctly
        db = Mock()
        input_function = Mock(side_effect = ["A", "1", "1999"])
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.side_effect = [[(1, "Publisher E")], [("Game A", "Action", 39.99)]]
        cli.games_by_publisher_year()

        self.assertEqual(input_function.call_count, 3)
        self.assertEqual(cli.cur.execute.call_count, 2)

    def test_total_global_sales_rejects_invalid_category(self):         # Checks that if an invalid category is chosen for total_global_sales_by_category, it is handled correctly
        db = Mock()
        input_function = Mock(return_value = "Random")
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.total_global_sales_by_category()

        input_function.assert_called_once()
        self.assertEqual(cli.cur.execute.call_count, 0)

    def test_total_global_sales_by_genre(self):             # Checks that if genre is chosen for total_global_sales_by_category, it is handled correctly
        db = Mock()
        input_function = Mock(return_value = "genre")
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = []
        cli.total_global_sales_by_category()

        input_function.assert_called_once()
        self.assertEqual(cli.cur.execute.call_count, 1)

    def test_total_global_sales_by_platform(self):             # Checks that if platform is chosen for total_global_sales_by_category, it is handled correctly
        db = Mock()
        input_function = Mock(return_value = "platform")
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.cur.fetchall.return_value = []
        cli.total_global_sales_by_category()

        input_function.assert_called_once()
        self.assertEqual(cli.cur.execute.call_count, 1)

    def test_run_exits_when_user_selects_exit(self):            # Checks that if the user selects to exit, input is only called for once and exit is handled correctly
        db = Mock()
        input_function = Mock(return_value = "4")
        cli = VideoGameSalesCLI(db, input_function = input_function)
        cli.run()

        input_function.assert_called_once()

if __name__ == "__main__":
    unittest.main()
# Programmer: Ernest Velasquez
# Purpose: CS 333 Final Project Database Unit Tests

import unittest
from database import Database
from unittest.mock import patch, Mock

class TestDatabase(unittest.TestCase):
    def test_database_initialization(self):             # Check for correct database initialization
        db = Database(dbname = "test_database", user = "test_user", password = "test_password")
        self.assertIsNone(db.conn)
        self.assertIn("dbname=test_database", db.conn_info)
        self.assertIn("user=test_user", db.conn_info)

    @patch('database.psycopg.connect')          
    def test_database_connect(self, mock_connect):      # Check to ensure the database connection is established properly
        db = Database("test_database", "test_user", "test_password")
        mock_connect.return_value = Mock()
        db.connect()

        self.assertEqual(db.conn, mock_connect.return_value)
        self.assertTrue(db.conn.autocommit)
        mock_connect.assert_called_once_with(db.conn_info)

    def test_database_close(self):                      # Check close is called successfully
        db = Database("test_database", "test_user", "test_password")
        db.conn = Mock()
        db.close()

        db.conn.close.assert_called_once()

    @patch('database.psycopg.connect')
    def test_database_get_connection_creates_connection(self, mock_connect):    # Check that a new database connection is made when there's no existing one
        db = Database("test_database", "test_user", "test_password")
        mock_connect.return_value = Mock()
        result = db.get_connection()

        self.assertEqual(result, mock_connect.return_value)
        mock_connect.assert_called_once_with(db.conn_info)

    def test_database_get_connection_uses_existing(self):    # Check that existing database connection gets used
        db = Database("test_database", "test_user", "test_password")
        db.conn = Mock()
        result = db.get_connection()

        self.assertEqual(result, db.conn)

    def 
    
if __name__ == "__main__":
    unittest.main()
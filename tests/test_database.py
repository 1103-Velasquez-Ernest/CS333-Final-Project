# Programmer: Ernest Velasquez
# Purpose: CS 333 Final Project Database Unit Tests

import unittest
from database import Database

class TestDatabase(unittest.TestCase):
    def test_database_initialization(self):
        db = Database(dbname = "test_database", user = "test_user", password = "test_password")
        self.assertIsNone(db.conn)
        self.assertIn("dbname=test_database", db.conn_info)
        self.assertIn("user=test_user", db.conn_info)
    
if __name__ == "__main__":
    unittest.main()
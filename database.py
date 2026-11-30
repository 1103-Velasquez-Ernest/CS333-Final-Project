# Programmer: Ernest Velasquez
# Purpose: CS 457 Final Project Database Connection Class

import psycopg

class Database: 		# Connection class to the postgres database
	def __init__(self, dbname, user, password, host="localHost", port=5432):
		self.conn_info = f"dbname={dbname} user={user} password={password} host={host} port={port}"
		self.conn = None

	def connect(self):
		self.conn = psycopg.connect(self.conn_info)
		self.conn.autocommit = True

	def close(self):
		if self.conn:
			self.conn.close()

	def get_connection(self):
		if not self.conn:
			self.connect()
		return self.conn

	def clear_existing_tables(self):
		with self.get_connection().cursor() as cur:
			cur.execute("""
				TRUNCATE TABLE sales, games, genres, platforms, publishers
				RESTART IDENTITY CASCADE;
			""")
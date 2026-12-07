# Programmer: Ernest Velasquez
# Purpose: Video Game Sales Database CS 457 Final Project
# Kaggle dataset: https://www.kaggle.com/datasets/sidtwr/videogames-sales-dataset [The CSV used is video games sales as of 12/22/16]

import os
from dotenv import load_dotenv

load_dotenv()

from database import Database
from load_data_pandas import load_data
from video_game_sales_cli import VideoGameSalesCLI

def main():
	db = Database(dbname = os.getenv("DB_NAME"), user = os.getenv("DB_USER"), password = os.getenv("DB_PASSWORD"), host = os.getenv("DB_HOST"), port = int(os.getenv("DB_PORT")))
	db.connect()		# Open the database connection
	db.clear_existing_tables() # Clear existing tables first if needed to avoid conflicts
	load_data(db)		# Now load in the data into the database
	with db.get_connection().cursor() as cur:
		cur.execute("SET log_statement = 'all';")
	
	cli = VideoGameSalesCLI(db)	# Start the CLI
	cli.run()
	db.close()			# Close the database connection

if __name__ == "__main__":
	main()
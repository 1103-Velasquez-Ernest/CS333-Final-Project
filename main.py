# Programmer: Ernest Velasquez
# Purpose: Video Game Sales Database CS 457 Final Project
# Kaggle dataset: https://www.kaggle.com/datasets/sidtwr/videogames-sales-dataset [The CSV used is video games sales as of 12/22/16]

from database import Database
from load_data_pandas import load_data
from video_game_sales_cli import VideoGameSalesCLI

def main():
	db = Database(dbname = "game_sales", user = "cs457finalproject", password = "CS457WorkPass")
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
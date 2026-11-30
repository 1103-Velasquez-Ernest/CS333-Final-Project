# Programmer: Ernest Velasquez
# Purpose: Using pandas to read csv file cleanly for the database

import pandas as pd
from database import Database

def load_data(db):
	# Read the CSV of the video games sales into a DataFrame
	df = pd.read_csv("vgsales.csv")

	# Remove unneccessary columns for this project
	df = df.drop(columns=['Other_Sales', 'Critic_Score', 'Critic_Count', 'User_Score', 'User_Count', 'Developer', 'Rating'])

	# To be safe, remove any rows where necessary information is missing
	df = df.dropna(subset=['Name', 'Publisher', 'Platform', 'Genre', 'Year_of_Release'])
	df.rename(columns={
		'Year_of_Release': 'Year'
	}, inplace=True)
	df['Year'] = df['Year'].astype(int)
	df['NA_Sales'] = df['NA_Sales'].astype(float)
	df['EU_Sales'] = df['EU_Sales'].astype(float)
	df['JP_Sales'] = df['JP_Sales'].astype(float)
	df['Global_Sales'] = df['Global_Sales'].astype(float)

	# Insert the data into the database
	conn = db.get_connection()
	cur = conn.cursor()
	conn.autocommit = True
	for _, row in df.iterrows():				# ON CONFLICT removes duplicates
		# Insert into the tables while preventing duplicates
		cur.execute(
			"INSERT INTO genres(genre_name) VALUES (%s) ON CONFLICT(genre_name) DO NOTHING;",
			(row['Genre'],)
		)
		cur.execute(
			"INSERT INTO platforms(platform_name) VALUES (%s) ON CONFLICT(platform_name) DO NOTHING;",
			(row['Platform'],)
		)
		cur.execute(
			"INSERT INTO publishers(publisher_name) VALUES (%s) ON CONFLICT(publisher_name) DO NOTHING;",
			(row['Publisher'],)
		)

		# Get IDs for these columns
		cur.execute("SELECT genre_id FROM genres WHERE genre_name=%s;", (row['Genre'],))
		genre_id = cur.fetchone()[0]

		cur.execute("SELECT platform_id FROM platforms WHERE platform_name=%s;", (row['Platform'],))
		platform_id = cur.fetchone()[0]

		cur.execute("SELECT publisher_id FROM publishers WHERE publisher_name=%s;", (row['Publisher'],))
		publisher_id = cur.fetchone()[0]
		
		# Now having the IDs, insert into games table
		cur.execute(
			"""
			INSERT INTO games(name, platform_id, genre_id, publisher_id, release_year)
			VALUES(%s, %s, %s, %s, %s)
			ON CONFLICT(name, platform_id) DO NOTHING;
			""",
			(row['Name'], platform_id, genre_id, publisher_id, row['Year'])
		)
		
		# Get Game ID
		cur.execute("SELECT game_id FROM games WHERE name=%s AND platform_id=%s;", (row['Name'], platform_id))
		game_id = cur.fetchone()[0]

		# Lastly insert into sales table
		cur.execute(
			"""
			INSERT INTO sales(game_id, na_sales, eu_sales, jp_sales, global_sales)
			VALUES(%s, %s, %s, %s, %s)
			ON CONFLICT(game_id) DO NOTHING;
			""",
			(game_id, row['NA_Sales'], row['EU_Sales'], row['JP_Sales'], row['Global_Sales'])
		)
	cur.close()
	print("Data loaded successfully using Pandas!")










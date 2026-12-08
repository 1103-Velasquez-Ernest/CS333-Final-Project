# Programmer: Ernest Velasquez
# Purpose: Video Game Sales Database CLI for CS 457 Final Project

from database import Database

class VideoGameSalesCLI:
	def __init__(self, db: Database, input_function=input):
		self.db = db
		self.conn = db.get_connection()
		self.cur = self.conn.cursor()
		self.input_function = input_function

	def show_menu(self):
		print("\n===== Explore Sales of Video Games! (333 Update) =====")
		print("1. Highest-selling game by genre and region")
		print("2. List games by publisher and year")
		print("3. Total global sales by genre or platform")
		print("4. Exit program")

	def highest_selling_by_genre_region(self):
		self.cur.execute("Select genre_id, genre_name FROM genres ORDER BY genre_name;")
		genres = self.cur.fetchall()
		if not genres: 
			print("No genres found in the database.")
			return

		print("\nSelect a genre:")
		for i, (gid, name) in enumerate(genres, start=1):
			print(f"  {i}.  {name}")

		try: 
			genreChoice = int(self.input_function("Enter genre number: "))
			genre_id, genre_name = genres[genreChoice - 1]
			if genreChoice < 1 or genreChoice > len(genres):
				print("Invalid choice.")
				return
		except ValueError:
			print("Please enter a valid number.")
			return
		
		regions = ["NA", "EU", "JP", "Global"]
		print("\nSelect a region:")
		for i, r in enumerate(regions, start=1):
			print(f"  {i}.  {r}")

		try:
			regionChoice = int(self.input_function("Enter region number: "))
			if regionChoice < 1 or regionChoice > 4:
				print("Invalid choice.")
				return
		except ValueError:
			print("Please enter a valid number.")
			return

		region_column = ["na_sales", "eu_sales", "jp_sales", "global_sales"][regionChoice - 1]

		self.cur.execute(f"""
			SELECT g.name, s.{region_column} 
			FROM games g
			JOIN sales s ON g.game_id = s.game_id
			WHERE g.genre_id = %s
			ORDER BY s.{region_column} DESC
			LIMIT 1;
		""", (genre_id,))
		result = self.cur.fetchone()
		if result:
			print(f"\nThe highest-selling game in the {genre_name} genre for {regions[regionChoice - 1]} is: {result[0]} ({result[1]}M)")
		else: 
			print("No data found for that genre/region.")

	def games_by_publisher_year(self):
		pFirstLetter = self.input_function("Enter the first letter of the publisher you'd like to inspect: ").strip()
		if not pFirstLetter.isalpha() or len(pFirstLetter) != 1:
			print("Please enter a single letter.")
			return
		
		self.cur.execute("""
			SELECT publisher_id, publisher_name
			FROM publishers
			WHERE publisher_name ILIKE %s
			ORDER BY publisher_name;
		""", (f"{pFirstLetter}%",))
		matches = self.cur.fetchall()
		
		if not matches:
			print(f"No publishers found starting with '{pFirstLetter}'.")
			return

		print("\nMatching publishers:")
		for i, (pid, pname) in enumerate(matches, start=1):
			print(f"{i}. {pname}")

		try:
			choice = int(self.input_function("\nEnter the number of the publisher you'd like to inspect: "))
			if choice < 1 or choice > len(matches):
				print("Invalid choice.")
				return
		except ValueError:
			print("Please enter a valid number.")
			return

		publisher_id, publisher_name = matches[choice - 1]	

		yearChoice = self.input_function("Enter a year between 1980 and 2020: ").strip()
		if not yearChoice.isdigit():
			print("\nInvalid input. Please enter a valid number.")
			return
		year = int(yearChoice)
		if year < 1980 or year > 2020:
			print("Invalid year. Please enter a valid year.")
			return

		self.cur.execute("""
			SELECT g.name, ge.genre_name, s.global_sales
			FROM games g
			JOIN genres ge On g.genre_id = ge.genre_id
			JOIN publishers p ON g.publisher_id = p.publisher_id
			JOIN sales s ON g.game_id = s.game_id
			WHERE p.publisher_name = %s AND g.release_year = %s
			ORDER BY s.global_sales DESC;
		""", (publisher_name, year))
		rows = self.cur.fetchall()
		if rows:
			print(f"\nGames by {publisher_name} released in {year}:")
			for row in rows:
				print(f" {row[0]}  |  Genre: {row[1]}  |  Global Sales: {row[2]}M")
		else:
			print("\nNo games found from that publisher for that year.")

	def total_global_sales_by_category(self):
		cat = self.input_function("Enter 'genre' or 'platform': ").strip().lower()
		if cat == "genre":
			self.cur.execute("""
				SELECT ge.genre_name, SUM(s.global_sales)
				FROM games g
				JOIN genres ge ON g.genre_id = ge.genre_id
				JOIN sales s ON g.game_id = s.game_id
				GROUP BY ge.genre_name
				ORDER BY SUM(s.global_sales) DESC;
			""")
			title = "Total Global Sales by Genre"
		elif cat == "platform":
			self.cur.execute("""
				SELECT pl.platform_name, SUM(s.global_sales)
				FROM games g
				JOIN platforms pl ON g.platform_id = pl.platform_id
				JOIN sales s ON g.game_id = s.game_id
				GROUP BY pl.platform_name
				ORDER BY SUM(s.global_sales) DESC;
			""")
			title = "Total Global Sales by Platform"
		else:
			print("\nInvalid category. Please enter 'genre' or 'platform'.")
			return
		rows = self.cur.fetchall()
		print(f"\n{title}:")
		for row in rows:
			print(f"  {row[0]}: {row[1]}M")

	def run(self):
		while True:
			self.show_menu()
			userChoice = self.input_function("\nEnter choice: ").strip()
			if userChoice == "1":
				self.highest_selling_by_genre_region()
			elif userChoice == "2":
				self.games_by_publisher_year()
			elif userChoice == "3":
				self.total_global_sales_by_category()
			elif userChoice == "4":
				print("Exiting program!")
				break
			else:
				print("\nInvalid Choice. Please enter a number from 1 to 4.")
import pandas as pd

# Define the selected players list
selected_players = [
    "Stephen Curry", "Luka Doncic", "Damian Lillard", "Shai Gilgeous-Alexander", "Devin Booker", 
    "Jrue Holiday", "Tyrese Haliburton", "Jalen Brunson", "Anthony Edwards", "James Harden",
    "LeBron James", "Kevin Durant", "Jayson Tatum", "Giannis Antetokounmpo", "Jimmy Butler", 
    "Paul George", "Kawhi Leonard", "Zion Williamson", "Mikal Bridges", "Scottie Barnes",
    "Nikola Jokic", "Joel Embiid", "Bam Adebayo", "Anthony Davis", "Victor Wembanyama", 
    "Domantas Sabonis", "Evan Mobley", "Jaren Jackson Jr.", "Rudy Gobert", "Chet Holmgren"
]

# Read the CSV file
df = pd.read_csv("final_nba_super_team_avg_stats_with_salary.csv")

# Ensure only selected players are considered
df = df[df["personName"].isin(selected_players)]

# Set personName as a categorical type with a defined order
df["personName"] = pd.Categorical(df["personName"], categories=selected_players, ordered=True)

# Sort dataframe based on the defined order
df = df.sort_values("personName")

# Save to a new CSV file
df.to_csv("final_ordered_players.csv", index=False)

# Display the sorted DataFrame
# print(df)

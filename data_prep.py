import pandas as pd

# File paths for the datasets
data_files = [
    "regular_season_box_scores_2010_2024_part_1.csv",
    "regular_season_box_scores_2010_2024_part_2.csv",
    "regular_season_box_scores_2010_2024_part_3.csv"
]

# List of selected players in the exact order needed
selected_players = [
    "Stephen Curry", "Luka Doncic", "Damian Lillard", "Shai Gilgeous-Alexander", "Devin Booker", 
    "Jrue Holiday", "Tyrese Haliburton", "Jalen Brunson", "Anthony Edwards", "James Harden",
    "LeBron James", "Kevin Durant", "Jayson Tatum", "Giannis Antetokounmpo", "Jimmy Butler", 
    "Paul George", "Kawhi Leonard", "Zion Williamson", "Mikal Bridges", "Scottie Barnes",
    "Nikola Jokic", "Joel Embiid", "Bam Adebayo", "Anthony Davis", "Victor Wembanyama", 
    "Domantas Sabonis", "Evan Mobley", "Jaren Jackson Jr.", "Rudy Gobert", "Chet Holmgren"
]

# Reorder the salaries to match the exact order of the selected players
salaries = [
    51915615,  # Stephen Curry
    40064220,  # Luka Doncic
    45640084,  # Damian Lillard
    33386850,  # Shai Gilgeous-Alexander
    36016200,  # Devin Booker
    34954667,  # Jrue Holiday
    42170000,  # Tyrese Haliburton
    24960000,  # Jalen Brunson
    42100000,  # Anthony Edwards
    35640000,  # James Harden
    47607350,  # LeBron James
    47649433,  # Kevin Durant
    34800000,  # Jayson Tatum
    45640084,  # Giannis Antetokounmpo
    45183960,  # Jimmy Butler
    45640084,  # Paul George
    45640084,  # Kawhi Leonard
    47607350,  # Zion Williamson
    23000000,  # Mikal Bridges
    41800500,  # Scottie Barnes
    50400000,  # Nikola
    51000000,  # Embiid
    32600060,  # Bam Adebayo
    40600080,  # Anthony Davis
    12000000,  # Victor Wembanyama
    40500000,  # Domantas Sabonis
    38600700,  # Evan Mobley
    25250000,  # Jaren Jackson Jr.
    41000000,  # Rudy Gobert
    10800000   # Chet Holmgren
]

# Create a DataFrame for player names and salaries
salary_df = pd.DataFrame({
    "personName": selected_players,
    "salary": salaries
})

# Columns to extract

columns_to_extract = [
    "personName", "season_year", "fieldGoalsMade", "threePointersMade", "freeThrowsPercentage", 
    "reboundsOffensive", "reboundsDefensive", "assists", "steals", "blocks"
]

'''
columns_to_extract = [
    "personName", "season_year", "fieldGoalsPercentage", "threePointersPercentage", "freeThrowsPercentage", 
    "reboundsOffensive", "reboundsDefensive", "assists", "steals", "blocks"
]
'''

# Read and filter the datasets
filtered_data = []
for file in data_files:
    try:
        df = pd.read_csv(file, usecols=columns_to_extract)
        df_filtered = df[(df["personName"].isin(selected_players)) & (df["season_year"] == "2023-24")]
        filtered_data.append(df_filtered)
    except FileNotFoundError:
        print(f"File {file} not found, skipping.")
    except Exception as e:
        print(f"Error reading {file}: {e}")

# Combine data from all files
final_df = pd.concat(filtered_data, ignore_index=True)

# Compute average stats per player
average_stats = final_df.groupby("personName").mean(numeric_only=True).reset_index()

# Merge the salary DataFrame with the average stats DataFrame
final_df_with_salary = pd.merge(average_stats, salary_df, on="personName", how="left")

# Save to CSV
output_file = "final_nba_super_team_avg_stats_with_salary.csv"
final_df_with_salary.to_csv(output_file, index=False)
print(f"Filtered dataset with salaries saved to {output_file}")

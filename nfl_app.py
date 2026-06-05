import nflreadpy as nfl
import pandas as pd

def download_and_save_player_stats(years, output_filename="nfl_player_stats.xlsx"):
    """
    Downloads NFL player stats for specified years and saves them to an Excel file.

    Args:
        years (list[int]): A list of years for which to download player stats.
        output_filename (str): The name of the Excel file to save the stats to.
    """
    print(f"Downloading NFL player stats for years: {years}...")
    try:
        # nflreadpy returns a Polars DataFrame, convert to pandas for easier Excel export
        player_stats_polars = nfl.load_player_stats(years)
        player_stats_df = player_stats_polars.to_pandas()

        print(f"Successfully downloaded {len(player_stats_df)} player stats entries.")

        # Save the DataFrame to an Excel file
        player_stats_df.to_excel(output_filename, index=False)
        print(f"Player stats saved to {output_filename}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Example usage: Download player stats for the 2025 and 2026 seasons
    seasons_to_download = [2025]
    download_and_save_player_stats(seasons_to_download)

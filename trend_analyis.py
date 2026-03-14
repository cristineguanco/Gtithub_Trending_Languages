import pandas as pd

print("Loading gold dataset...")

df = pd.read_parquet("data_lake/gold/github_language_stats.parquet")

print("Computing trend scores...")

df["trend_score"] = df["total_stars"] / df["repo_count"]

df = df.sort_values(by="trend_score", ascending=False)

print("Saving trend dataset...")

df.to_parquet("data_lake/gold/github_language_trends.parquet")

print("Trend analysis complete")

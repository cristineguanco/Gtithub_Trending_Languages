import pandas as pd

print("Loading silver dataset...")

df = pd.read_parquet("data_lake/silver/github_trending_clean.parquet")

print("Generating stack insights...")

language_counts = df["language"].value_counts().reset_index()
language_counts.columns = ["language", "repo_count"]

language_counts.to_parquet("data_lake/gold/github_stack_analysis.parquet")

print("Stack analysis complete")

#Task 3
import pandas as pd
import numpy as np


file_path = "data/trends_clean.csv"
df = pd.read_csv(file_path)

print(f"Loaded data: {df.shape}")

print("\nFirst 5 rows:")
print(df.head())

avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score   : {int(avg_score):,}")
print(f"Average comments: {int(avg_comments):,}")

scores = df["score"].values

mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)

max_score = np.max(scores)
min_score = np.min(scores)

print("\n--- NumPy Stats ---")
print(f"Mean score   : {int(mean_score):,}")
print(f"Median score : {int(median_score):,}")
print(f"Std deviation: {int(std_score):,}")
print(f"Max score    : {int(max_score):,}")
print(f"Min score    : {int(min_score):,}")


top_category = df["category"].value_counts().idxmax() # Category with most stories
print(f"\nCategory with most stories: {top_category}")


max_comments_idx = df["num_comments"].idxmax() # Story with most comments
top_story = df.loc[max_comments_idx]

print("\nMost commented story:")
print(f"Title   : {top_story["title"]}")
print(f"Comments: {top_story["num_comments"]}")


df["engagement"] = df["num_comments"] / (df["score"] + 1)
df["is_popular"] = df["score"] > avg_score

output_path = "data/trends_analysed.csv"
df.to_csv(output_path, index=False)

print(f"\nSaved analysed data to {output_path}")

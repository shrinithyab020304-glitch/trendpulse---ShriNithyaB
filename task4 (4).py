#TAsk4
import pandas as pd
import matplotlib.pyplot as plt
import os


df = pd.read_csv("data/trends_analysed.csv")

os.makedirs("outputs", exist_ok=True)

def shorten(title, max_len=50):
    return title[:max_len] + "..." if len(title) > max_len else title

top10 = df.sort_values(by="score", ascending=False).head(10)

titles = [shorten(t) for t in top10["title"]]

plt.figure()
plt.barh(titles, top10["score"])
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.title("Top 10 Hacker News Stories by Score")

plt.gca().invert_yaxis()  # highest score on top

plt.savefig("outputs/chart1_top_stories.png")
plt.show()

category_counts = df["category"].value_counts()

plt.figure()
plt.bar(category_counts.index, category_counts.values)

plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.title("Stories per Category")

plt.savefig("outputs/chart2_categories.png")
plt.show()

popular = df[df["is_popular"] == True]
non_popular = df[df["is_popular"] == False]

plt.figure()
plt.scatter(popular["score"], popular["num_comments"], label="Popular")
plt.scatter(non_popular["score"], non_popular["num_comments"], label="Not Popular")

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")

plt.legend()

plt.savefig("outputs/chart3_scatter.png")
plt.show()


fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Chart 1
axes[0].barh(titles, top10["score"])
axes[0].set_title("Top Stories")
axes[0].invert_yaxis()

# Chart 2
axes[1].bar(category_counts.index, category_counts.values)
axes[1].set_title("Categories")

# Chart 3
axes[2].scatter(popular["score"], popular["num_comments"], label="Popular")
axes[2].scatter(non_popular["score"], non_popular["num_comments"], label="Not Popular")
axes[2].set_title("Score vs Comments")

fig.suptitle("TrendPulse Dashboard")

plt.savefig("outputs/dashboard.png")
plt.show()
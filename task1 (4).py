# Task 1
import requests
import time
from datetime import datetime
import os
import json

headers = {"User-Agent": "TrendPulse/1.0"}


def fetch_top_stories():
    url = "https://hacker-news.firebaseio.com/v0/topstories.json"

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()[:500]   # increased to ensure enough data
    except Exception as e:
        print("Error fetching top stories:", e)
        return []


def fetch_story(story_id):
    url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching story {story_id}: {e}")
        return None


def categorize(title):
    if not title:
        return "other"

    title = title.lower()

    if any(word in title for word in ["ai","software","tech","code","computer","data","cloud","api","gpu","llm"]):
        return "technology"

    elif any(word in title for word in ["war","government","country","president","election","climate","attack","global"]):
        return "worldnews"

    elif any(word in title for word in ["nfl","nba","fifa","sport","team","player","league","championship"]):
        return "sports"

    elif any(word in title for word in ["research","study","space","physics","biology","discovery","nasa","genome"]):
        return "science"

    elif any(word in title for word in ["movie","film","music","netflix","book","show","award","streaming"]):
        return "entertainment"

    return "other"


def main():
    story_ids = fetch_top_stories()
    collected_data = []

    # NEW: category limits
    category_counts = {
        "technology": 0,
        "worldnews": 0,
        "sports": 0,
        "science": 0,
        "entertainment": 0
    }

    for i, story_id in enumerate(story_ids):
        story = fetch_story(story_id)

        if story is None:
            continue

        title = story.get("title", "")
        category = categorize(title)

        # NEW: skip "other" + enforce 25 per category
        if category not in category_counts:
            continue

        if category_counts[category] >= 25:
            continue

        category_counts[category] += 1

        data = {
            "post_id": story.get("id"),
            "title": title,
            "category": category,
            "score": story.get("score", 0),
            "num_comments": story.get("descendants", 0),
            "author": story.get("by", "unknown"),
            "collected_at": datetime.now().isoformat()
        }

        collected_data.append(data)

        # NEW: stop at 125 total
        if len(collected_data) >= 125:
            break

        if i % 50 == 0:
            print(f"Processed {i} stories...")

    print(f"\nTotal stories collected: {len(collected_data)}")

    # Show sample
    for item in collected_data[:5]:
        print(item)

    # NEW: Save JSON file
    os.makedirs("data", exist_ok=True)

    date_str = datetime.now().strftime("%Y%m%d")
    filename = f"data/trends_{date_str}.json"

    with open(filename, "w") as f:
        json.dump(collected_data, f, indent=4)

    print(f"\nSaved {len(collected_data)} stories to {filename}")

    print("\nSleeping for 2 seconds (as per requirement)...")
    time.sleep(2)


if __name__ == "__main__":
    main()

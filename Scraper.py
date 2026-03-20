import requests
from bs4 import BeautifulSoup
import csv
import json

# URL of news website
URL = "https://news.ycombinator.com/"

def fetch_headlines(url):
    try:
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        headlines = []

        # Hacker News headlines
        for item in soup.find_all("span", class_="titleline"):
            title = item.text
            link = item.find("a")["href"]

            headlines.append({
                "title": title,
                "link": link
            })

        return headlines

    except Exception as e:
        print("Error:", e)
        return []


def save_to_csv(data, filename="headlines.csv"):
    with open(filename, "w", newline='', encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["title", "link"])
        writer.writeheader()
        writer.writerows(data)
    print("Saved to CSV ✅")


def save_to_json(data, filename="headlines.json"):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
    print("Saved to JSON ✅")


def main():
    print("Fetching headlines...")

    headlines = fetch_headlines(URL)

    if headlines:
        for i, item in enumerate(headlines, 1):
            print(f"{i}. {item['title']}")
        
        save_to_csv(headlines)
        save_to_json(headlines)
    else:
        print("No data found ❌")


if __name__ == "__main__":
    main()
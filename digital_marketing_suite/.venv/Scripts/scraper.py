import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_python_events():
    url = "https://www.python.org/events/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    events = []
    for li in soup.select(".list-recent-events li"):
        title = li.find("h3").get_text(strip=True)
        date = li.find("time").get_text(strip=True)
        events.append({"Title": title, "Date": date})

    df = pd.DataFrame(events)
    df.to_csv("data/python_events.csv", index=False)
    print("✅ Scraped and saved python_events.csv")

if __name__ == "__main__":
    scrape_python_events()

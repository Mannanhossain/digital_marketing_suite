import requests
from bs4 import BeautifulSoup
import pandas as pd

print("Digital Marketing Suite Started...")

# Example: scrape Python.org titles
url = "https://www.python.org"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

titles = [a.text for a in soup.select(".widget-title")]
df = pd.DataFrame(titles, columns=["Titles"])
print(df)

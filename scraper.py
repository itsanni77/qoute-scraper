import requests
from bs4 import BeautifulSoup
import pandas as pd

response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.text, "html.parser")

quotes = []
for q in soup.find_all("div", class_="quote"):
    text = q.find("span", class_="text").get_text()
    author = q.find("small", class_="author").get_text()
    tags = [tag.get_text() for tag in q.find_all("a", class_="tag")]
    quotes.append({"quote": text, "author": author, "tags": ", ".join(tags)})

df = pd.DataFrame(quotes)
df.to_csv("quotes.csv", index=False)
print(f"Scraped {len(df)} quotes. Saved to quotes.csv")
print(df.head())
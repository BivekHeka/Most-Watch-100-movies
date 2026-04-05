from bs4 import BeautifulSoup
import requests

response = requests.get("https://news.ycombinator.com/news")
soup = BeautifulSoup(response.text, "html.parser")

article_texts = []
article_links = []
article_upvotes = []

rows = soup.find_all("tr", class_="athing")

for row in rows:
    title_tag = row.find("span", class_="titleline").find("a")
    article_texts.append(title_tag.getText())
    article_links.append(title_tag.get("href"))

    # Score may not exist
    subtext = row.find_next_sibling("tr").find("span", class_="score")
    score = int(subtext.getText().split()[0]) if subtext else 0
    article_upvotes.append(score)

# Find the highest upvoted article
largest_num = max(article_upvotes)
largest_index = article_upvotes.index(largest_num)

print("Highest Upvoted Article:")
print(article_texts[largest_index])
print(article_links[largest_index])
print("Upvotes:", largest_num)
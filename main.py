from bs4 import BeautifulSoup
import lxml

with open("D:/Python/movie_ranking/index.html") as file:
    contents = file.read()

soup = BeautifulSoup(contents, "lxml")
print(soup.title)
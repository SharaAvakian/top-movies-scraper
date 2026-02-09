import requests
from bs4 import BeautifulSoup
import lxml
URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

soup = BeautifulSoup(requests.get(URL).content, "lxml")

for titles in soup.select("h3",class_="title")[::-1]:
    lone_titles = titles.text.split("\n")[0]
    print(f"{lone_titles}")

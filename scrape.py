from bs4 import BeautifulSoup
import fetch # Requests import van de file die ik zelf heb gemaakt

soup = BeautifulSoup(fetch.page.content, 'html.parser')

print(soup.h1.text)
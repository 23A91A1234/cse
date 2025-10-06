import requests
from bs4 import BeautifulSoup

req = requests.get("https://www.geeksforgeeks.org/c/c-programming-language/")

soup = BeautifulSoup(req.content,"html.parser")
res=soup.article

print(res)
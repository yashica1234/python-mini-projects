import requests

query=input("what query you want to search for news:")
api = "f0707997af3c4cb39b49f8ff80dbcd9e"

url = f"https://newsapi.org/v2/everything?q=tesla&from=2026-05-27&sortBy=publishedAt&apiKey=f0707997af3c4cb39b49f8ff80dbcd9e"
print(url)
r=requests.get(url)
data=r.json()
print(data)
articles = data["articles"]
for index, article in enumerate(articles):
    print(index + 1, article["title"], article["url"])
    print("\n****************************************\n")

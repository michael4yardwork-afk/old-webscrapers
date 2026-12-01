import urllib.request
import re

symbol=input("Enter a search term:  ")
print(symbol)
link=f"https://www.ebay.com/sch/i.html?_from=R40&_trksid=p2380057.m570.l1313&_nkw={symbol}&_sacat=0"
x=urllib.request.urlopen(link)
source = x.read()
source=str(source)

prices = "a" + "(.*?)" + "a"


titles = re.findall(str(prices), str(source))

print(titles)
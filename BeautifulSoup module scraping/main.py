from bs4 import BeautifulSoup as bs
import requests
symbol=input("Enter a stock symbol:   ")
x=requests.get(f'https://www.marketwatch.com/investing/stock/{symbol}')
source=x.text
#print(x.text)
soup = bs(source, "html.parser")
#tag=soup.find_all("li")
#tag=str(tag)
#tag=soup.find(id="primary")
tag=soup.find_all(class_="primary")
data = (f"Open Price: {tag[16]} \nDay Range: {tag[17]} \n52 Week Range: {tag[18]} \nMarket Cap: {tag[19]} \nShares Outstanding: {tag[20]} \nPublic Float: {tag[21]}  \nBeta: {tag[22]} \nRev. per Employee: {tag[23]} \nP/E Ratio: {tag[24]} \nEPS: {tag[25]} \nYield: {tag[26]} \nDividend: {tag[27]} \nEx-Dividend Date: {tag[28]} \nShort Interest: {tag[29]} \n% of Float Shorted: {tag[30]} \nAverage Volume: {tag[31]}")
data=data.replace('''<span class="primary">''', '''''')
data=data.replace("</span>","")
data=data.replace('''<span class="primary is-na">''', "")
print(data)
#print(tag[17:25])
#print(soup.prettify())
#div, ul, li, span
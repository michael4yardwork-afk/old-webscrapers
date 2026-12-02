from bs4 import BeautifulSoup as bs
import requests
import string
import random
a=0
while True:
  try:
    file1=open("list.txt", "a+")
    file2=open("importantdata.txt","a+")
    file1.seek(0)
    file2.seek(0)
    symbol=string.ascii_lowercase[random.randint(0,int(len(string.ascii_lowercase))-1)]+string.ascii_lowercase[random.randint(0,int(len(string.ascii_lowercase))-1)]+string.ascii_lowercase[random.randint(0,int(len(string.ascii_lowercase))-1)]#+string.ascii_lowercase[random.randint(0,int(len(string.ascii_lowercase))-1)]
#    symlist=["amzn","tsla","zom","optt","aitx","amc"]
#    symbol=symlist[a]
    x=requests.get(f'https://www.marketwatch.com/investing/stock/{symbol}')
    source=x.text
    soup = bs(source, "html.parser")
    tag=soup.find_all(class_="primary")
    data = (f"{tag[24]}")    
    data=data.replace('''<span class="primary">''', '''''')
    data=data.replace("</span>","")
    data=data.replace('''<div class="primary t-last ignore-color">
<bg-quote class="j-price" field="last"></bg-quote>
</div>''','''N/A''')
    data=data.replace('''<span class="primary is-na">''', "")
    if data=="N/A":
      raise Exception("No Data Availible")
    if not data.find("/")==-1:
      print(data)
      print("invalid")
      raise Exception("No Data Availible")
    try:
      data=float(data)
    except:
      print("MISSING DATA 2")
      print(data)
      
  except:
    print("MISSING DATA ERROR: ",symbol)
  else:
    print(symbol,data)
    file1.writelines(f"{symbol} = {data}\n")
    print("Process Completed")
    try:
      if float(data)>=50:
        file2.writelines(f"{symbol} = {data}\n")
        print("+1 file2")
    except:
      print("")
  finally:
    file1.close()
    file2.close()
    a=a+1

    #if not isinstance(data, float or int):
     # raise Exception("No Data Availible")


#from bs4 import BeautifulSoup as bs
#import requests
#file1=open("list.txt", "a+")
#file1.seek(0)
#symbol=input("Enter a stock symbol:   ")
#x=requests.get(f'https://www.marketwatch.com/investing/stock/{symbol}')
#source=x.text
#soup = bs(source, "html.parser")
#tag=soup.find_all(class_="primary")
#data = (f"{tag[22]}")
#data=data.replace('''<span class="primary">''', '''''')
#data=data.replace("</span>","")
#data=data.replace('''<span class="primary is-na">''', "")
#print(data)
#file1.writelines(f"{symbol} = {data}")
#file1.close()
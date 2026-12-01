import urllib.request
from re import findall
scorenumber=93
#42916
while True:
  try:
    file1 = open("linklist1.txt","a+")
    file1.seek(0)
    link="https://www.8notes.com/scores/"+str(scorenumber)+".asp"
    link=link.strip()
    x=urllib.request.urlopen(link)
    fullcode = x.read()
    reg_str = "<audio" + "(.*?)" + "></audio>"
    res = findall(reg_str, str(fullcode))
    #8notes.com    
    res=str(res[0])
  except:
    print("MISSING LINK ERROR: ",scorenumber)
    scorenumber=scorenumber+1
  else:
    res=res.replace('''id="demo0" src="''','''https://www.8notes.com''')
    res=res.replace('"','')
    file1.writelines(str(scorenumber)+":")
    file1.writelines(str(res)+"\n")
    print(res)
    scorenumber=scorenumber+1
    print("Process Completed")
  finally:
    file1.close()
    #seperate bach inventions
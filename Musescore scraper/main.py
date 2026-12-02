import urllib.request
import re
#scorenumber=6437800
scorenumber=22114
#scores start to appear after about 400
#checks about 100 links per minute
while scorenumber<6438052:
  try:
    file1 = open("linklist.txt","a+")
    file1.seek(0)
    link="https://www.musescore.com/user/33456843/scores/"+str(scorenumber)
    link=link.strip()
    x=urllib.request.urlopen(link)
  except:
    print("missing link error",scorenumber)
    scorenumber=scorenumber+1
  else:
    print("check 1/4")
    fullcode = x.read()
    reg_str = "<link" + "(.*?)" + ">"
    print("check 2/4")
#reg_str = '<link type="image/svg+xml" href=' + '(.*?)' + 'rel="preload" as="image" importance="high">'
    res = re.findall(reg_str, str(fullcode))
    print("check 3/4")
    output=res[0]
    output=output.replace('type="image/svg+xml" href=','')
    output=output.replace('rel="preload" as="image" importance="high"','')
    output=output.replace('type="image/png" href=','')
    print("check 4/4")
    print(output)
    file1.writelines(str(scorenumber)+":")
    file1.writelines(output+"\n")
    scorenumber=scorenumber+1
    print("Process Completed")
  finally:
    file1.close()
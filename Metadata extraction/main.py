import urllib.request
import re
x=urllib.request.urlopen(input("Enter a url:    "))
test_str = str(x.read())
#print("The original string is : ", str(test_str))
# regex to extract required strings
reg_str = "<meta" + "(.*?)" + ">"
res = re.findall(reg_str, test_str)
print('''
The metadata extracted :    ''' + str(res))
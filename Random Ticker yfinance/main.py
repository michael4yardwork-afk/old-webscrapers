import yfinance as yf
import random
#sort the list:
txt = open("pe_ratio.txt", "a+")
txt.seek(0)
#Read file and convert it to string, saved as variable "txtWritten"
txtWritten = str(txt.read())
#Convert string to list, splitting it up between every enter
txtItemsList = txtWritten.split("\n")
TraversedList = []
i = 0
x = 0
y = 0
z = 0
'''
#Traversal to extract numerical data from the list, and save it to a list which will prepare it to be sorted
while i < len(txtItemsList):
    InBetween = txtItemsList[i]
    InBetween = float(InBetween[4:])
    #print(InBetween)
    TraversedList.append(InBetween)
    #print(TraversedList)
    i = i+1
    txt.close()
TraversedList.sort(reverse = True)

print(TraversedList)
print("Sorting Complete!")
'''
input("Press Enter to continue...")
while True:
    letter1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    letter2 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    letter3 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    txt = open("pe_ratio.txt", "a+")
    symbol = letter1[z] + letter2[y] + letter3[x]
    x = x+1
    if x == 26:
        x = 0
        y = y+1
    if y == 26:
        y = 0
        z = z+1
    if z == 26:
        z = 0
        print("All 3 digit symbols have been scanned")
        input("")
    try:
        stock = yf.Ticker(symbol)
        #Use the split function to split the text file into a list, and then sort it from greatest to least
        pe_ratio = stock.info['trailingPE']
        txt.write("\n" + symbol + " " + str(pe_ratio))
        #txtItemsList = txtItemsList.sort()        
        print("STOCK FOUND: ", symbol + " " + str(pe_ratio))
    except KeyError:
        print("No stock found")
    txt.close()


""
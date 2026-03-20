import requests
from bs4 import BeautifulSoup
import time 
URL='https://www.thehindu.com/news/international/'
response=requests.get(URL)
print("The response code is :",response)

soup=BeautifulSoup(response.content,'html.parser')
headlines=soup.find_all('h3')
for headline in headlines:
    print(headline.text,end="\r")
    time.sleep(2)


import requests
import time 
from fake_useragent import UserAgent

url = "https://www.flipkart.com/all/~cs-8eb19d6afed337c546ceef617f9b0f8b/pr?sid=jek,p31&marketplace=FLIPKART&restrictLocale=true"

session = requests.Session()

headers = {

    "accept-encoding":"gzip, deflate, br, zstd",
    "accept-language":"en-GB,en-US;q=0.9,en;q=0.8,hi;q=0.7",
    "connection":"keep-alive",
   
}


proxy_auth = "181.209.103.98"
proxies = {

    "http":f"http//{proxy_auth}",
    "https":f"https//{proxy_auth}"
}

time.sleep(2)
r = session.get(url, headers=headers,proxies=proxies)

# r = requests.get(url)
# print(r.text)

with open("file.html","w") as f:
    f.write(r.text) 
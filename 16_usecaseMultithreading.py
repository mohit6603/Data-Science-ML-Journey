'''
real world example - Multithreading for I/O bound task
scnerio - web scraping
web scraping often involves making numerous requests to fetch web pages. 
these tasks are I/O bound because they spend a lot of time waiting for responses from servers.
multithreading can significantly improve the performance by allowing multiple web pages to be fetched concurrently.
'''

#pip install requests
#pip install beautifulsoup4

import threading
import requests
from bs4 import BeautifulSoup

urls = [
    'https://docs.langchain.com/',
    'https://docs.langchain.com/oss/python/build-overview',
    'https://docs.langchain.com/oss/python/langchain/overview'
]

def fetch_content(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content,'html.parser')
    print(f'fetched {len(soup.text)} characters from {url}')

threads = []

for url in urls:
    thread = threading.Thread(target=fetch_content, args=(url,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("All web pages fetched")
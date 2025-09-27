"""
    Problem Statement: Develop a web scraper that extracts data from a public website and stores it in a CSV file.

    Steps to Complete:

    Use libraries like requests and BeautifulSoup for scraping.
    Extract relevant data and format it into a list.
    Write the data to a CSV file using the csv library.

    Tools/Datasets/Platforms:

    Programming Language: Python 3.x.
    Libraries: requests, BeautifulSoup, csv.
"""
# importing important Libraries
import os
import requests
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import pandas as pd
import csv
import re

load_dotenv()

url = "https://en.wikipedia.org/wiki/List_of_highest-grossing_films"

userAgent = os.getenv("user_agent")
tableName = os.getenv('table_name')

headers = {
    "User-Agent": userAgent
}


try:
    response= requests.get(url,headers=headers)
    response.raise_for_status()
    print(response.status_code)

    #print(response.content)
    #print(response.text)
    soup = BeautifulSoup(response.text,"lxml")
    #print(soup.prettify())
    #print(soup.find('table'))
    
    table = soup.find('table',class_= tableName)
    #print(table)
    #print(table.find_all('th'))
    headings = [th.get_text(strip=True) for th in table.find("tr").find_all("th")][:-1]
    #print(headings)

    rows = []
    for row in table.find_all('tr')[1:]:
        cols = row.find_all(['td','th'])
        cols = [col.get_text(strip=True) for col in cols]
        if len(cols) > 1:
            cols[1] = re.sub(r"\D", "", cols[1])
        rows.append(cols)
    rows = [row[:-1] for row in rows]
    #print(rows)
    df = pd.DataFrame(rows,columns=headings)
    print(df.head())
    # df.to_csv('highest_grossing_movies.csv',index=False)

    with open("highest_grossing_movies.csv","w",newline="",encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headings)
        writer.writerows(rows)

except Exception as e:
    print(e)
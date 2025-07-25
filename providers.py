# Use this script to compile a list of all enabled KB providers


# Python libraries used
from tqdm import tqdm
import csv
import json
import requests
import yaml


# Write extracted data to a file
f = csv.writer(open('AllProviders.csv', 'w', newline='', encoding='utf-8'), delimiter='\t', quotechar='"')

# Identify column headings for that file
f.writerow(('Provider Name',))  # comma after single variable entries keeps each character of the output from being treated like a separate field


# Access the config file data; enter the path according to where you've saved the files on your machine
with open('C:/config_KB.yml', 'r') as file:
    config = yaml.safe_load(file)


# Get URL for the API being accessed
baseURL = config.get('baseURL')

# Get Key for the API being accessed
wskey = config.get('key')


startIndex = 1
itemsPerPage = 50


NumberLookup = requests.get(baseURL + '/rest/providers/search?alt=json&wskey=' + wskey + '&startIndex=' + str(startIndex) + '&itemsPerPage=1')
data = NumberLookup.json()
totalResults = int(data.get('os:totalResults'))


# Calculate number of pages to fetch
totalPages = (totalResults + itemsPerPage - 1) // itemsPerPage  # calculates total pages


with tqdm(total=totalPages, desc="Fetching Provider data", unit="page") as pbar:
   while startIndex <= totalResults:
      response = requests.get(baseURL + '/rest/providers/search?alt=json&wskey=' + wskey + '&startIndex=' + str(startIndex) + '&itemsPerPage=50')
      data = response.json()
      entries = data.get('entries')

      for entry in entries:
          provider = entry.get('kb:provider_name')
          f.writerow((provider,))  # see note above regarding use of comma

      startIndex += itemsPerPage
      pbar.update(1)

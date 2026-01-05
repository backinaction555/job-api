import requests
import json
from dotenv import load_dotenv
import os
cwd = os.getcwd()
load_dotenv(dotenv_path=rf"{cwd}\api_key.env")
print('I am running this file:', __file__)
load_dotenv
api_key = os.getenv("Jooble_api_key")
url = 'https://jooble.org/api'
keywords = "python"
location = ""
page = 1
result = 50
jobs_dict = {}

while True:
    response = requests.post(url + f'/{api_key}', json={"keywords": keywords, "location": location, 'page': page, 'ResultOnPage' : result})
    

    data = response.json()
    jobs = data['jobs']

    for x in jobs:
        jobs_dict[x['title']] = x['location'], x['salary'], x['link']


    if len(jobs)<result:
          break
    page +=1
    

job_location = list(jobs_dict.values())[0]
job_salary = list(jobs_dict.values())[1]
job_link = list(jobs_dict.values())[2]
print(response.status_code)
print(len(jobs_dict))
print(os.getcwd())
with open(f'job_results_{keywords}.txt', 'w', encoding= 'utf-8') as write_file:
          json.dump(jobs_dict, write_file, indent=4)


import pandas as pd 
import numpy as np
import lxml
from bs4 import BeautifulSoup


import requests
information=[]
companies=[]
ratings=[]
info=[]
salary_offered=[]
interviews=[]
jobs_offered=[]
for k in range(1,20):
   web= f"https://www.ambitionbox.com/list-of-companies?page={k}"
   head = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)""AppleWebKit/537.36 (KHTML, like Gecko)" "Chrome/126.0.0.0 Safari/537.36"}
   response = requests.get(web,headers=head)
   soup = BeautifulSoup(response.text,"lxml")
   
   webpage = soup.prettify()

   for tag in soup.find_all("h2",class_="companyCardWrapper__companyName"):
      companies.append(tag.text.strip())

   for rate  in soup.find_all("div",class_="rating_star_container"):
      ratings.append(rate.text.strip())

   for index,inf  in enumerate(soup.find_all("div",class_="companyCardWrapper__tertiaryInformation")):
      info.append(inf.text.strip())
      information.append(info[index].split())
  
for i in (information):
   
      salary_offered.append(i[2])
      interviews.append(i[3])
      jobs_offered.append(i[4])
salary_offered = [s.replace("Salaries", "") for s in salary_offered]
interviews = [s.replace("Interviews", "") for s in interviews]
jobs_offered = [s.replace("Jobs", "") for s in jobs_offered]

dict={
   "Comapanies":  companies,
   "Jobs_offered": jobs_offered,
   "Interviews _done": interviews,
   "Ratings": ratings,
   "Avg_Salaries":salary_offered,
}

df = pd.DataFrame(dict)
df.to_csv("tera_bhai_ne_kari_web_scarp.csv")
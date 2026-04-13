import requests
import pandas as pd


response = requests.get("https://jsonplaceholder.typicode.com/users")
#print(response.status_code)
#print(response.json())

data = response.json()
df = pd.DataFrame([data])
df.to_csv("api_output.csv", index=False)

users = response.json()

if response.status_code == 200:
    for user in users:
        print("Name :", user['name'], ' Email :',user['email'])
else:
    print("Failed with Status code: ", response.status_code)
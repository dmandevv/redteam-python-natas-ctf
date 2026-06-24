import requests

URL = "http://natas23.natas.labs.overthewire.org"
AUTH = ("natas23", "<password>")

def send():
    response = requests.post(url=URL, auth=AUTH, data={"passwd": "11natasiloveyou"})
    print(response.text)

send()
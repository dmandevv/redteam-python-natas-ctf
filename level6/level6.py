import requests

def inspect():
    url = "http://natas6.natas.labs.overthewire.org/includes/secret.inc"
    auth = ("natas6", "<password>")
    response = requests.get(url=url, auth=auth)
    print(response.text)   

inspect()
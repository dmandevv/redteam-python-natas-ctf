import requests

def inspect():
    url = "http://natas1.natas.labs.overthewire.org/"
    auth = ("natas1", "<password>")
    response = requests.get(url, auth=auth)
    for line in response.text.split("\n"):
        if "natas2" in line:
            print(line)

inspect()
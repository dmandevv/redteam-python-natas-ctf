import requests
import html
from bs4 import BeautifulSoup
import base64

URL = "http://natas8.natas.labs.overthewire.org"
SOURCE_CODE_URL = "http://natas8.natas.labs.overthewire.org/index-source.html"
AUTH = ("natas8", "<password>")

def get_source_code():
    response = requests.get(url=SOURCE_CODE_URL, auth=AUTH)
    soup = BeautifulSoup(html.unescape(response.text), 'html.parser')
    return soup.prettify()

def get_response():
    response = requests.get(url=URL, auth=AUTH)
    return response.text

def decode_secret(secret):
    binary_secret = bytes.fromhex(secret)
    reversed_secret = binary_secret[::-1]
    decoded_secret = base64.b64decode(reversed_secret)
    print(f"Decoded secret: {decoded_secret.decode('utf-8')}")
    return decoded_secret

def inspect():
    decoded_secret = decode_secret("3d3d516343746d4d6d6c315669563362")
    response = requests.post(url=URL, auth=AUTH, data={"secret": decoded_secret, "submit": "submit"})
    print(html.unescape(response.text))

inspect()
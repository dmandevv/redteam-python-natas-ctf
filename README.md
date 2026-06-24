# Natas CTF

Python scripts for solving [OverTheWire: Natas](https://overthewire.org/wargames/natas/) — a web security wargame focused on HTTP exploitation, auth bypass, and source code analysis.

## Progress

| Level | Technique |
|---|---|
| [Level 0](level0/) | HTTP GET + filter response text for password |
| [Level 1](level1/) | Same as level 0 — right-click disabled in browser, irrelevant to Python |
| [Level 2](level2/) | Directory listing on `files/` revealed a text file containing the password |
| [Level 3](level3/) | `robots.txt` revealed a hidden directory; directory listing inside contained the password |
| [Level 4](level4/) | Spoofed the `Referer` header to bypass access control checking request origin |
| [Level 5](level5/) | Modified `loggedin` cookie from `0` to `1` to bypass login check |
| [Level 6](level6/) | Fetched exposed `includes/secret.inc` to retrieve secret, then POSTed it to get the password |
| [Level 7](level7/) | Local file inclusion (LFI) — injected `/etc/natas_webpass/natas8` into `page` query parameter |
| [Level 8](level8/) | Reversed the encoding (hex decode → string reverse → base64 decode) to recover the secret |
| [Level 9](level9/) | Command injection — injected `. /etc/natas_webpass/natas10` into unsanitized `grep` shell command |
| [Level 10](level10/) | Same command injection as level 9 |
| [Level 11](level11/) | XOR known-plaintext attack — recovered repeating key from default cookie, forged `showpassword=yes` |
| [Level 12](level12/) | Unrestricted file upload → RCE — uploaded a `.php` payload via spoofed `filename` field, executed it to read the password |
| [Level 13](level13/) | Bypassed `exif_imagetype()` check with a GIF-magic-byte polyglot — image header + PHP payload in one file |
| [Level 14](level14/) | SQL injection — closed the string and added an always-true `OR` condition to bypass login |
| [Level 15](level15/) | Blind SQL injection — extracted the password char-by-char via `SUBSTRING` + boolean oracle, parallelized across 32 positions with a thread pool |
| [Level 16](level16/) | Filtered command injection — bypassed the blocklist with `$(...)` substitution and an inverted dictionary-word oracle |
| [Level 17](level17/) | Time-based blind SQL injection — `SLEEP()` timing oracle with confirmation sampling to reject timing noise |
| [Level 18](level18/) | Session hijacking — brute-forced predictable integer `PHPSESSID`s (1–640) to find the admin session |
| [Level 19](level19/) | Session hijacking — decoded hex `PHPSESSID` to reveal `<id>-<user>` scheme, forged `<n>-admin` and brute-forced |
| [Level 20](level20/) | Newline injection into a custom PHP session handler — injected `\n admin 1` into the `name` field to smuggle a second key-value pair into the session file, setting `$_SESSION["admin"]=1` on re-parse |
| [Level 21](level21/) | Cross-site session poisoning — POSTed `admin=1` to an experimenter subdomain that stored all request params into `$_SESSION` unfiltered, then replayed that `PHPSESSID` on the main site which trusted `$_SESSION["admin"]` blindly |
| [Level 22](level22/) | Redirect bypass — `header("Location: /")` queues a redirect but doesn't halt PHP; used `allow_redirects=False` in `requests` to read the response body before the redirect was followed |
| [Level 23](level23/) | PHP loose type juggling — `"11iloveyou" > 10` coerces the string to `11` (strips trailing non-numeric chars), satisfying both the numeric comparison and the `strstr` substring check |
| [Level 24](level24/) | `strcmp` type confusion — passing an array via `passwd[]=` causes `strcmp` to return `NULL` on older PHP; `!NULL` is `true`, bypassing the string comparison entirely |
| [Level 25](level25/) | LFI filter bypass + log poisoning → RCE — bypassed `str_replace("../", "")` with `....//`, injected a PHP payload into the User-Agent header which was written unsanitized to a log file, then used LFI to `include()` the log and execute it |
| [Level 26](level26/) | Insecure deserialization — crafted a serialized PHP `Logger` object with `exitMsg` set to a PHP payload and `logFile` pointing to `img/exploit.php`, sent it base64-encoded as the `drawing` cookie; `unserialize` reconstructed it, `__destruct` wrote the payload to disk, then GET the file for RCE |
| [Level 27](level27/) | SQL truncation attack — exploited inconsistent input handling (`substr` vs `trim` vs raw) across functions to create a duplicate padded username, log in with it, and have `dumpData`'s `trim()` return the original user's password |
| [Level 28](level28/) | ECB cut-and-paste — mapped block structure of AES-ECB encrypted SQL queries, aligned the LIKE-closing `%'` and a UNION injection on block boundaries, spliced blocks from two ciphertexts to forge a valid injection the server decrypted and executed |
| [Level 29](level29/) | Perl `open()` command injection — bypassed file existence check with null byte `\x00`, bypassed `natas` string filter with shell glob `n?t?s`, exploited two-arg `open()` pipe mode via `\| command \x00` |
| [Level 30](level30/) | Perl `param()` type confusion — sent parameters as arrays so `$dbh->quote(value, type)` received an integer type arg that disabled quoting, allowing raw SQL injection through `OR 1=1` |
| [Level 31](level31/) | Perl `<ARGV>` file read — sent dual `file` params (string `"ARGV"` + dummy upload), populated `@ARGV` via query string without `=`, exploited `<$file>` diamond operator reading from `<ARGV>` to read the password file |

## Tools Used

- `requests` — HTTP requests with basic auth, custom headers, cookies
- `base64` — decoding/encoding cookie and secret payloads
- `urllib.parse` — URL decoding cookie values
- `itertools.cycle` — repeating the XOR key across the plaintext
- `concurrent.futures` — `ThreadPoolExecutor` for parallel blind-SQLi extraction

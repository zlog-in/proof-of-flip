# last_word.py - compute BIP39 word 24 from words 1-23 and the 3 flipped bits
# Python 3 standard library only. Run offline, next to english.txt:
#     python3 last_word.py
import hashlib

WORDLIST_SHA256 = "2f5eed53a4727b4bf8880d8f3f199efc90e58503646d9ff8eff3a2ed3b24dbda"

data = open("english.txt", "rb").read()
assert hashlib.sha256(data).hexdigest() == WORDLIST_SHA256, "wrong english.txt"
wl = data.decode().split()

words = input("Words 1-23, separated by spaces: ").lower().split()
bits3 = input("The 3 flipped bits of row 24 (e.g. 101): ").strip()
assert len(words) == 23, "need exactly 23 words"
assert len(bits3) == 3 and set(bits3) <= set("01"), "need 3 digits, 0 or 1"
for w in words:
    assert w in wl, "not in wordlist: " + w

bits = "".join(format(wl.index(w), "011b") for w in words) + bits3  # 256 bits
entropy = int(bits, 2).to_bytes(32, "big")
checksum = format(hashlib.sha256(entropy).digest()[0], "08b")  # first 8 bits
index = int(bits3 + checksum, 2)

print("Indexes 1-23:", " ".join(str(wl.index(w)) for w in words))
print("Word 24:", wl[index])
print("Index 24:", index)
print("Checksum bits:", checksum)

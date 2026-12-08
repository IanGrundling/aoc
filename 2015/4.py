import hashlib

def generate_hash(key: str):
    return hashlib.md5(key.encode("utf-8")).hexdigest()

with open("input.txt") as f:
    for line in f.readlines():
        secret_key = line.strip()

    key = ""
    i = 0

    # Part 1
    while key[:5] != "00000":
        i += 1
        key = generate_hash(str(secret_key) + str(i))

    print(i)

    key = ""
    i = 0

    # Part 2
    while key[:6] != "000000":
        i += 1
        key = generate_hash(str(secret_key) + str(i))

    print(i)

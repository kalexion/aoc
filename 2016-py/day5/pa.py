import hashlib

with open("input.txt", "r") as file:
    text = file.read().strip()

to_app = 0
times = 0
password = ""

while times < 8:
    hash_value = hashlib.md5(f"{text}{to_app}".encode()).hexdigest()

    if hash_value.startswith("00000"):
        print(hash_value[5])
        password += hash_value[5]
        times += 1

    to_app += 1

print("Password:", password)

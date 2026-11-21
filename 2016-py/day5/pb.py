import hashlib

with open("input.txt", "r") as file:
    text = file.read().strip()

to_app = 0
times = 0
password = [" "] * 8

while times < 8:
    hash_value = hashlib.md5(f"{text}{to_app}".encode()).hexdigest()
    to_app += 1

    if not hash_value.startswith("00000") or not hash_value[5].isdigit():
        continue

    pos = int(hash_value[5])

    if pos > 7 or password[pos] != " ":
        continue

    print(str(pos) + " " + hash_value[6])
    password[pos] = hash_value[6]
    times += 1

print("Password:", "".join(password))

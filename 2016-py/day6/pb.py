inputs = []

message = [" "] * 8

with open("input.txt", "r") as file:
    for line in file:
        inputs.append(list(line.strip()))

for i in range(8):
    freq = {}

    for inp in inputs:
        if inp[i] in freq:
            freq[inp[i]] += 1
        else:
            freq[inp[i]] = 1

    min_value = float("inf")

    for key, value in freq.items():
        min_value = min(min_value, value)

    to_app = ""

    for key, value in freq.items():
        if value == min_value:
            to_app = key

    message[i] = to_app

print("".join(message))

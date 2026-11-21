def decrypt(name, sector_id):
    result = ""

    for char in name:
        if char == "-":
            result += " "
        else:
            shift = sector_id % 26
            decrypted = chr((ord(char) - ord("a") + shift) % 26 + ord("a"))
            result += decrypted

    return result


with open("input.txt", "r") as file:
    for line in file:
        name, rest = line.rsplit("-", 1)
        sector_id = int(rest.split("[")[0])

        decrypted_name = decrypt(name, sector_id)

        if "northpole" in decrypted_name:
            print("Room:", decrypted_name)
            print("Sector ID:", sector_id)
            break

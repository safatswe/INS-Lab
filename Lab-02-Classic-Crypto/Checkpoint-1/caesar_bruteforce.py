
cipher = "odroboewscdrolocdcwkbdmyxdbkmdzvkdpybwyeddrobo"

# Try all possible 26 shifts
for shift in range(26):
    decrypted = ""

    for char in cipher:
        # Decrypt each character
        new_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        decrypted += new_char

    print("Shift", shift, ":", decrypted)


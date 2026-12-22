def compare_hashes(h1, h2):
    binary1 = bin(int(h1, 16))[2:].zfill(len(h1) * 4)
    binary2 = bin(int(h2, 16))[2:].zfill(len(h2) * 4)

    same = sum(a == b for a, b in zip(binary1, binary2))

    print("Total bits:", len(binary1))
    print("Same bits:", same)
    print("Different bits:", len(binary1) - same)


print("MD5:")
compare_hashes(
    "648dd3155221a486de31dc0ac05dad16",
    "3c5ec370340526a430272b778565a8d4"
)

print("\nSHA-256:")
compare_hashes(
    "b8499281d694e6104846a5b8d85e1a04505266821294831cf2cc84c2ec19b65e",
    "ae9920f26989f8967c04a0a2d2d9e0b78d2d2a67a3f90e4ab468d06f9bb5ca86"
)

# Lab 3: Symmetric Encryption and Hashing

**Course:** CSE-478 – Introduction to Computer Security

## Overview

This lab explores symmetric encryption using AES and cryptographic hashing using OpenSSL.

## Tasks Completed

1. AES encryption using CBC, CFB, and OFB modes.
2. ECB vs CBC image encryption.
3. Ciphertext corruption and error propagation.
4. Padding in block encryption.
5. Generating message digests using MD5, SHA-1, and SHA-256.
6. Keyed hashing using HMAC.
7. Randomness of one-way hashes and the avalanche effect.

**Bonus:** Python program to count matching and different bits between hashes.

## Tools Used

- Ubuntu Linux
- OpenSSL
- GHex
- Python 3

## Files

- `REPORT.md` – Complete lab report, commands, results, and observations.
- `compare_hashes.py` – Bonus Python program.
- `.txt` files – Input messages for experiments.
- `.bin` files – Encrypted and corrupted ciphertexts.
- `.bmp` files – Original and encrypted images.

## How to Run the Bonus Program

```bash
python3 compare_hashes.py
```

## Conclusion

The experiments demonstrate AES encryption modes, error propagation, padding, message digests, HMAC, and the avalanche effect.

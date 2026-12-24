
# Lab 4: Symmetric and Asymmetric Cryptography

**Course:** CSE-478 – Introduction to Computer Security Lab

## Objectives

- Implement AES encryption and decryption using ECB and CFB modes.
- Implement RSA encryption and decryption.
- Generate and verify RSA digital signatures.
- Generate SHA-256 hashes of files.
- Measure execution time and compare AES and RSA performance using graphs.

## Technologies Used

- Python 3
- Cryptography
- Matplotlib
- Hashlib

## Project Structure

```text
Lab-04/
├── main.py
├── message.txt
├── README.md
├── REPORT.md
├── keys/
│   ├── aes_128.key
│   ├── aes_256.key
│   ├── rsa_private.pem
│   └── rsa_public.pem
├── graphs/
│   ├── aes_performance.png
│   └── rsa_performance.png
├── aes_*.bin
├── aes_*_decrypted.txt
├── rsa_encrypted.bin
├── rsa_decrypted.txt
└── signature.bin
```

## Installation

Install Python and create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required libraries:

```bash
pip install cryptography matplotlib
```

## Execution

Run the program:

```bash
python main.py
```

## Menu Options

| Option | Function |
|---|---|
| 1 | AES Encryption and Decryption |
| 2 | RSA Encryption and Decryption |
| 3 | RSA Digital Signature and Verification |
| 4 | SHA-256 File Hashing |
| 5 | Execution Time and Performance Graphs |
| 6 | Exit |

## Key Features

- AES-128 and AES-256 encryption using ECB and CFB modes.
- RSA encryption and decryption using OAEP with SHA-256.
- RSA digital signatures using PSS with SHA-256.
- SHA-256 file hashing.
- Automatic key generation and storage.
- Encrypted data and signatures are saved to files.
- Performance graphs are generated and saved in the `graphs/` directory.

## Performance Analysis

The program measures AES performance for 128, 192, and 256-bit keys and RSA performance for 1024, 1536, 2048, 3072, and 4096-bit keys.

The generated graphs are:

- `graphs/aes_performance.png`
- `graphs/rsa_performance.png`

**Note:** Standard AES supports only 128, 192, and 256-bit keys. The installed cryptography library also enforces a minimum RSA key size of 1024 bits.

## References

- https://cryptography.io/en/latest/
- https://docs.python.org/3/library/hashlib.html
- https://matplotlib.org/stable/



# Lab 4 Report: Symmetric and Asymmetric Cryptography

**Course:** CSE-478 – Introduction to Computer Security Lab  
**Student:** Safiul Hasan Safat  
**Department:** Software Engineering  
**Institution:** Shahjalal University of Science and Technology (SUST)

---

## 1. Introduction

The objective of this lab is to understand and implement symmetric and asymmetric cryptographic techniques using Python. The program demonstrates AES encryption and decryption, RSA encryption and decryption, RSA digital signatures, and SHA-256 hashing.

The program also measures the execution time of AES and RSA operations and generates performance graphs to compare their behavior with different key sizes.

## 2. Objectives

1. Implement AES encryption and decryption using ECB and CFB modes.
2. Implement RSA encryption and decryption.
3. Generate and verify RSA digital signatures.
4. Generate SHA-256 hashes of files.
5. Measure the execution time of cryptographic operations.
6. Generate graphs to compare AES and RSA performance.

## 3. Tools and Technologies

- Python 3.14
- Cryptography library
- Matplotlib library
- Hashlib library
- Ubuntu Linux (WSL)
- Visual Studio Code / Nano text editor

## 4. Implementation and Task Description

### Task 1: AES Encryption and Decryption

AES (Advanced Encryption Standard) is a symmetric encryption algorithm. It uses the same secret key for both encryption and decryption.

The program implements AES using two modes:

**ECB (Electronic Codebook):**
- Encrypts each block independently.
- Requires padding when the input is not a multiple of the block size.
- The program uses PKCS7 padding.

**CFB (Cipher Feedback):**
- Uses an initialization vector (IV).
- Does not require padding.
- The program stores the IV together with the encrypted data so it can be retrieved during decryption.

The program supports AES-128 and AES-256 for encryption and decryption.

The AES keys are generated automatically and stored in the `keys/` directory. Encrypted and decrypted contents are saved in files.

### Task 2: RSA Encryption and Decryption

RSA is an asymmetric cryptographic algorithm. It uses two keys:

- Public key: Used for encryption.
- Private key: Used for decryption.

The program generates an RSA key pair and stores the keys in PEM format.

RSA encryption uses OAEP padding with SHA-256. The program encrypts the contents of `message.txt`, saves the encrypted data in `rsa_encrypted.bin`, reads the encrypted file, and decrypts it using the private key.

The decrypted result is saved in `rsa_decrypted.txt`.

### Task 3: RSA Digital Signature

A digital signature is used to verify the authenticity and integrity of data.

The program uses RSA with PSS padding and SHA-256.

The implementation performs the following operations:

1. Reads the original message file.
2. Generates a digital signature using the RSA private key.
3. Saves the signature in `signature.bin`.
4. Reads the original file and signature file.
5. Verifies the signature using the RSA public key.

If verification succeeds, the program displays a successful verification message.

### Task 4: SHA-256 Hashing

SHA-256 is a cryptographic hash function that generates a fixed-length 256-bit hash value.

The program reads the contents of `message.txt` and calculates its SHA-256 hash using Python's `hashlib` library.

The resulting hash is displayed on the console.

A small change in the original file produces a different hash value.

### Task 5: Execution Time and Performance Graphs

The program measures the encryption and decryption execution times for different AES and RSA key sizes.

**AES performance testing:**

The program tests:
- AES-128
- AES-192
- AES-256

The average execution time is calculated using repeated encryption and decryption operations.

**RSA performance testing:**

The program tests:
- RSA-1024
- RSA-1536
- RSA-2048
- RSA-3072
- RSA-4096

For each key size, the program generates an RSA key pair and measures encryption and decryption times.

The results are plotted using Matplotlib.

The generated graphs are saved as:

- `graphs/aes_performance.png`
- `graphs/rsa_performance.png`

## 5. Performance Results

### AES Performance

The following results were obtained during execution:

| AES Key Size | Encryption Time (seconds) | Decryption Time (seconds) |
|---|---:|---:|
| 128-bit | 0.00000117 | 0.00000117 |
| 192-bit | 0.00000084 | 0.00000081 |
| 256-bit | 0.00000068 | 0.00000065 |

**Observation:**

AES operations completed very quickly. The measured times were extremely small, and the results did not show a consistent increase with larger key sizes. This can happen because the operations are very short and measurement overhead and system conditions affect the results.

### RSA Performance

The following results were obtained during execution:

| RSA Key Size | Encryption Time (seconds) | Decryption Time (seconds) |
|---|---:|---:|
| 1024-bit | 0.00001205 | 0.00008457 |
| 1536-bit | 0.00001887 | 0.00035781 |
| 2048-bit | 0.00002753 | 0.00053812 |
| 3072-bit | 0.00004616 | 0.00158296 |
| 4096-bit | 0.00007902 | 0.00389666 |

**Observation:**

RSA encryption and decryption times increased as the key size increased. RSA decryption took longer than encryption in these measurements. Larger RSA keys require more computational work, particularly for private-key operations.

## 6. Technical Limitations

The lab manual mentions testing at least five key sizes starting from 16 bits. However, standard AES does not support arbitrary key sizes such as 16 or 32 bits. Its standardized key sizes are 128, 192, and 256 bits.

Therefore, the program uses all three valid AES key sizes for performance testing and AES-128 and AES-256 for the required encryption/decryption features.

The installed Python cryptography library also enforces a minimum RSA key size of 1024 bits. Therefore, the RSA performance test uses five supported sizes: 1024, 1536, 2048, 3072, and 4096 bits.

## 7. How to Run the Program

### Step 1: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 2: Activate the virtual environment

```bash
source venv/bin/activate
```

### Step 3: Install required libraries

```bash
pip install cryptography matplotlib
```

### Step 4: Run the program

```bash
python main.py
```

### Step 5: Select a menu option

| Option | Operation |
|---|---|
| 1 | AES Encryption and Decryption |
| 2 | RSA Encryption and Decryption |
| 3 | RSA Digital Signature and Verification |
| 4 | SHA-256 Hashing |
| 5 | Execution Time and Performance Graphs |
| 6 | Exit |

## 8. Generated Files

The program generates and uses the following files:

- `keys/aes_128.key` – AES-128 secret key.
- `keys/aes_256.key` – AES-256 secret key.
- `keys/rsa_private.pem` – RSA private key.
- `keys/rsa_public.pem` – RSA public key.
- `rsa_encrypted.bin` – RSA encrypted data.
- `rsa_decrypted.txt` – RSA decrypted data.
- `signature.bin` – Generated digital signature.
- `graphs/aes_performance.png` – AES performance graph.
- `graphs/rsa_performance.png` – RSA performance graph.

The AES encryption/decryption operations also generate their corresponding output files.

Keys are generated automatically when they do not already exist and are reused in subsequent executions.

## 9. Conclusion

In this lab, symmetric and asymmetric cryptographic techniques were successfully implemented using Python.

AES encryption and decryption were performed using ECB and CFB modes. RSA encryption, decryption, and digital signature verification were also implemented successfully. SHA-256 hashing was used to generate a secure hash of a file.

Finally, execution times were measured for different AES and RSA key sizes, and performance graphs were generated using Matplotlib.

The experiment demonstrated the practical use of cryptographic algorithms and showed how key size can affect computational performance.

## 10. References

1. Python Cryptography Documentation: https://cryptography.io/en/latest/
2. Python Hashlib Documentation: https://docs.python.org/3/library/hashlib.html
3. Matplotlib Documentation: https://matplotlib.org/stable/
4. Python Documentation: https://docs.python.org/3/


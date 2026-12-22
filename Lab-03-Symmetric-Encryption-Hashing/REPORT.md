# CSE-478: Introduction to Computer Security Lab

# Lab 3: Symmetric Encryption and Hashing

## Objectives
- Perform symmetric encryption using AES.
- Compare ECB and CBC encryption modes.
- Study error propagation in different encryption modes.
- Understand padding in block encryption.
- Generate message digests using different hash algorithms.
- Generate keyed hashes using HMAC.
- Observe the avalanche effect of cryptographic hash functions.

---

## Task 1: AES Encryption Using Different Modes

### Commands

**AES-128-CBC**
```bash
openssl enc -aes-128-cbc -e -in message.txt -out aes-cbc.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

**AES-128-CFB**
```bash
openssl enc -aes-128-cfb -e -in message.txt -out aes-cfb.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

**AES-128-OFB**
```bash
openssl enc -aes-128-ofb -e -in message.txt -out aes-ofb.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

### Observation
Three AES encryption modes were tested: CBC, CFB, and OFB. All three encrypted files were successfully decrypted using the correct key and IV. The decrypted files matched the original message.

---

## Task 2: ECB vs CBC Encryption Using an Image

### Commands

**ECB encryption**
```bash
openssl enc -aes-128-ecb -e -in pic_original.bmp -out pic_ecb.bmp -K 00112233445566778889aabbccddeeff
```

**CBC encryption**
```bash
openssl enc -aes-128-cbc -e -in pic_original.bmp -out pic_cbc.bmp -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

**Restore the BMP header**
```bash
cp pic_ecb.bmp pic_ecb_view.bmp
cp pic_cbc.bmp pic_cbc_view.bmp

dd if=pic_original.bmp of=pic_ecb_view.bmp bs=1 count=54 conv=notrunc status=none
dd if=pic_original.bmp of=pic_cbc_view.bmp bs=1 count=54 conv=notrunc status=none
```

### Observation
The first 54 bytes of the original BMP image were copied to the encrypted images to restore their headers. Both encrypted images were opened and inspected. Neither displayed recognizable image details.

ECB encrypts identical plaintext blocks into identical ciphertext blocks, which can reveal patterns in some images. CBC uses an IV and chaining, which hides such repeated patterns.

---

## Task 3: Corrupted Ciphertext and Error Propagation

### Commands

The file `corruption.txt` was encrypted using four modes.

**ECB**
```bash
openssl enc -aes-128-ecb -e -in corruption.txt -out corrupted-ecb.bin -K 00112233445566778889aabbccddeeff
```

**CBC**
```bash
openssl enc -aes-128-cbc -e -in corruption.txt -out corrupted-cbc.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

**CFB**
```bash
openssl enc -aes-128-cfb -e -in corruption.txt -out corrupted-cfb.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

**OFB**
```bash
openssl enc -aes-128-ofb -e -in corruption.txt -out corrupted-ofb.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

One bit in the 30th byte of each ciphertext was modified using GHex. The corrupted files were then decrypted.

### Decryption Commands

```bash
openssl enc -aes-128-ecb -d -in corrupted-ecb.bin -out decrypted-ecb.txt -K 00112233445566778889aabbccddeeff

openssl enc -aes-128-cbc -d -in corrupted-cbc.bin -out decrypted-cbc.txt -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10

openssl enc -aes-128-cfb -d -in corrupted-cfb.bin -out decrypted-cfb.txt -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10

openssl enc -aes-128-ofb -d -in corrupted-ofb.bin -out decrypted-ofb.txt -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

### Observation

- **ECB:** The entire affected plaintext block became corrupted. Other blocks remained readable.
- **CBC:** The affected plaintext block became corrupted, and the corresponding bit in the next block was also flipped.
- **CFB:** The corruption affected the corresponding plaintext bit and subsequent feedback output. The plaintext recovered afterward.
- **OFB:** Only the corresponding plaintext bit changed. The remaining plaintext was unaffected.

### Conclusion
Different encryption modes have different error propagation properties. Encryption alone does not guarantee data integrity. Authentication mechanisms should also be used to detect tampering.

---

## Task 4: Padding in Block Encryption

### Commands

```bash
openssl enc -aes-128-ecb -e -in padding.txt -out padding-ecb.bin -K 00112233445566778889aabbccddeeff

openssl enc -aes-128-cbc -e -in padding.txt -out padding-cbc.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10

openssl enc -aes-128-cfb -e -in padding.txt -out padding-cfb.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10

openssl enc -aes-128-ofb -e -in padding.txt -out padding-ofb.bin -K 00112233445566778889aabbccddeeff -iv 0102030405060708090a0b0c0d0e0f10
```

### Results

| File | Size |
|---|---:|
| padding.txt | 24 bytes |
| padding-ecb.bin | 32 bytes |
| padding-cbc.bin | 32 bytes |
| padding-cfb.bin | 24 bytes |
| padding-ofb.bin | 24 bytes |

### Observation
AES has a block size of 16 bytes. ECB and CBC require padding because they encrypt complete blocks. Eight padding bytes were added to the 24-byte input.

CFB and OFB work like stream ciphers and do not require block padding. Their ciphertext sizes remained 24 bytes.

---

## Task 5: Generating Message Digests

### Commands

```bash
openssl dgst -md5 hash.txt
openssl dgst -sha1 hash.txt
openssl dgst -sha256 hash.txt
```

### Results

```text
MD5(hash.txt)= 2faa5ae7bcbd9aa36aa91afaa8aafc29

SHA1(hash.txt)= b882a5d66fd93dba1abb8927b7eb98a5d550224e

SHA2-256(hash.txt)= dd30cc1d13775afb185213924353366850e5dc23620d251060a4b8359ff7c55c
```

### Observation
Different hash algorithms produce different digest values for the same input file.

- MD5 produces 128-bit hashes.
- SHA-1 produces 160-bit hashes.
- SHA-256 produces 256-bit hashes.

A cryptographic hash is a one-way function and is not designed to recover the original message.

---

## Task 6: Keyed Hash and HMAC

### Commands

**HMAC-MD5**
```bash
openssl dgst -md5 -hmac "abcdefg" hash.txt
```

**HMAC-SHA1**
```bash
openssl dgst -sha1 -hmac "abcdefg" hash.txt
```

**HMAC-SHA256**
```bash
openssl dgst -sha256 -hmac "abcdefg" hash.txt
```

### Results

```text
HMAC-MD5(hash.txt)= 1ea3def73b273118cfcf36ed55763b2b

HMAC-SHA1(hash.txt)= 74f209a6f971f9ab3f783161d5876fc5f6e3859d

HMAC-SHA2-256(hash.txt)= ae5684d17673d2b373437a3f8462312d76ae04cb204375778c57c8b20003df40
```

### Testing Different Key Lengths

**Short key**
```bash
openssl dgst -sha256 -hmac "abc" hash.txt
```

Output:
```text
HMAC-SHA2-256(hash.txt)= a99a0c5783497db145b0ae133c712d29baf2982602ac66fbede848d2e10e08c9
```

**Long key**
```bash
openssl dgst -sha256 -hmac "this_is_a_much_longer_secret_key_for_testing" hash.txt
```

Output:
```text
HMAC-SHA2-256(hash.txt)= 6f9b2541afaa6333f70eac49ac743f2f94c2946c5eda7c17132afea7c3a1fd34
```

### Answer: Does HMAC require a fixed-size key?

No. HMAC accepts keys of different lengths. The underlying hash function processes the key according to its block size. Shorter keys are padded, while keys longer than the hash block size are first hashed.

---

## Task 7: Randomness of One-way Hash

### Commands

**Generate original MD5 and SHA-256 hashes**
```bash
openssl dgst -md5 randomness.txt
openssl dgst -sha256 randomness.txt
```

**Modify one bit of the input file using GHex.**

**Generate modified hashes**
```bash
openssl dgst -md5 randomness.txt
openssl dgst -sha256 randomness.txt
```

### Results

| Algorithm | Original H1 | Modified H2 |
|---|---|---|
| MD5 | 648dd3155221a486de31dc0ac05dad16 | 3c5ec370340526a430272b778565a8d4 |
| SHA-256 | b8499281d694e6104846a5b8d85e1a04505266821294831cf2cc84c2ec19b65e | ae9920f26989f8967c04a0a2d2d9e0b78d2d2a67a3f90e4ab468d06f9bb5ca86 |

### Observation
Only one bit of the original file was changed, but both hash outputs changed significantly. This demonstrates the avalanche effect of cryptographic hash functions.

---

## Bonus: Counting Matching Bits Between Hashes

A Python program named `compare_hashes.py` was created to count the same and different bits between the original and modified hashes.

### Results

```text
MD5:
Total bits: 128
Same bits: 72
Different bits: 56

SHA-256:
Total bits: 256
Same bits: 125
Different bits: 131
```

### Conclusion
Approximately half of the hash bits changed after modifying only one input bit. This demonstrates the avalanche effect.

---

## Overall Conclusion

This lab demonstrated symmetric encryption using AES, the differences between encryption modes, error propagation, block padding, message digests, HMAC, and the avalanche effect. The experiments showed how encryption and hashing help protect confidentiality and verify data integrity.


import os
import time
from pathlib import Path
import hashlib
import matplotlib.pyplot as plt

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding, hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding as rsa_padding
from cryptography.hazmat.decrepit.ciphers.modes import CFB


# ==========================================
# FILE AND FOLDER SETTINGS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

KEY_DIR = BASE_DIR / "keys"
GRAPH_DIR = BASE_DIR / "graphs"
INPUT_FILE = BASE_DIR / "message.txt"

KEY_DIR.mkdir(exist_ok=True)
GRAPH_DIR.mkdir(exist_ok=True)


# ==========================================
# KEY GENERATION AND STORAGE
# ==========================================

def generate_keys():

    aes128_file = KEY_DIR / "aes_128.key"
    aes256_file = KEY_DIR / "aes_256.key"

    if not aes128_file.exists():
        aes128_file.write_bytes(os.urandom(16))
        print("AES-128 key generated.")

    if not aes256_file.exists():
        aes256_file.write_bytes(os.urandom(32))
        print("AES-256 key generated.")

    private_file = KEY_DIR / "rsa_private.pem"
    public_file = KEY_DIR / "rsa_public.pem"

    if not private_file.exists() or not public_file.exists():

        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )

        public_key = private_key.public_key()

        private_file.write_bytes(
            private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            )
        )

        public_file.write_bytes(
            public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
        )

        print("RSA key pair generated.")


def load_aes_key(key_size):

    key_file = KEY_DIR / f"aes_{key_size}.key"
    return key_file.read_bytes()


def load_rsa_private_key():

    return serialization.load_pem_private_key(
        (KEY_DIR / "rsa_private.pem").read_bytes(),
        password=None
    )


def load_rsa_public_key():

    return serialization.load_pem_public_key(
        (KEY_DIR / "rsa_public.pem").read_bytes()
    )


# ==========================================
# 1. AES ENCRYPTION AND DECRYPTION
# ==========================================

def aes_operation():

    key_size = input("Enter AES key size (128 or 256): ").strip()

    if key_size not in ("128", "256"):
        print("Invalid AES key size.")
        return

    key_size = int(key_size)

    mode_name = input("Enter mode (ECB or CFB): ").strip().upper()

    if mode_name not in ("ECB", "CFB"):
        print("Invalid AES mode.")
        return

    key = load_aes_key(key_size)
    data = INPUT_FILE.read_bytes()

    if mode_name == "ECB":

        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(data) + padder.finalize()

        cipher = Cipher(
            algorithms.AES(key),
            modes.ECB()
        )

        encryptor = cipher.encryptor()

        start = time.perf_counter()
        encrypted = encryptor.update(padded_data) + encryptor.finalize()
        encryption_time = time.perf_counter() - start

        output_file = BASE_DIR / f"aes_{key_size}_ecb.bin"
        output_file.write_bytes(encrypted)

        # Read encrypted data from the saved file
        encrypted_data = output_file.read_bytes()

        decryptor = cipher.decryptor()

        start = time.perf_counter()
        decrypted_padded = (
            decryptor.update(encrypted_data) + decryptor.finalize()
        )

        unpadder = padding.PKCS7(128).unpadder()
        decrypted = (
            unpadder.update(decrypted_padded) + unpadder.finalize()
        )

        decryption_time = time.perf_counter() - start

    else:

        iv = os.urandom(16)

        cipher = Cipher(
            algorithms.AES(key),
            CFB(iv)
        )

        encryptor = cipher.encryptor()

        start = time.perf_counter()
        encrypted = encryptor.update(data) + encryptor.finalize()
        encryption_time = time.perf_counter() - start

        output_file = BASE_DIR / f"aes_{key_size}_cfb.bin"
        output_file.write_bytes(iv + encrypted)

        # Read IV and ciphertext from the saved file
        saved_data = output_file.read_bytes()
        saved_iv = saved_data[:16]
        encrypted_data = saved_data[16:]

        cipher = Cipher(
            algorithms.AES(key),
            CFB(saved_iv)
        )

        decryptor = cipher.decryptor()

        start = time.perf_counter()
        decrypted = (
            decryptor.update(encrypted_data) + decryptor.finalize()
        )

        decryption_time = time.perf_counter() - start

    decrypted_file = BASE_DIR / f"aes_{key_size}_{mode_name.lower()}_decrypted.txt"
    decrypted_file.write_bytes(decrypted)

    print(f"\nEncrypted file saved: {output_file.name}")

    print("\nDecrypted message:")
    print(decrypted.decode("utf-8"))

    print(f"\nDecrypted file saved: {decrypted_file.name}")

    print(f"\nEncryption time: {encryption_time:.8f} seconds")
    print(f"Decryption time: {decryption_time:.8f} seconds")


# ==========================================
# 2. RSA ENCRYPTION AND DECRYPTION
# ==========================================

def rsa_operation():

    public_key = load_rsa_public_key()
    private_key = load_rsa_private_key()

    data = INPUT_FILE.read_bytes()

    encryptor_padding = rsa_padding.OAEP(
        mgf=rsa_padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )

    start = time.perf_counter()

    encrypted = public_key.encrypt(
        data,
        encryptor_padding
    )

    encryption_time = time.perf_counter() - start

    output_file = BASE_DIR / "rsa_encrypted.bin"
    output_file.write_bytes(encrypted)

    encrypted_data = output_file.read_bytes()

    decryptor_padding = rsa_padding.OAEP(
        mgf=rsa_padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )

    start = time.perf_counter()

    decrypted = private_key.decrypt(
        encrypted_data,
        decryptor_padding
    )

    decryption_time = time.perf_counter() - start

    decrypted_file = BASE_DIR / "rsa_decrypted.txt"
    decrypted_file.write_bytes(decrypted)

    print("\nRSA encryption completed.")
    print("Encrypted file saved:", output_file.name)

    print("\nDecrypted message:")
    print(decrypted.decode("utf-8"))

    print(f"\nEncryption time: {encryption_time:.8f} seconds")
    print(f"Decryption time: {decryption_time:.8f} seconds")


# ==========================================
# 3. RSA DIGITAL SIGNATURE
# ==========================================

def rsa_signature():

    private_key = load_rsa_private_key()
    public_key = load_rsa_public_key()

    data = INPUT_FILE.read_bytes()

    start = time.perf_counter()

    signature = private_key.sign(
        data,
        rsa_padding.PSS(
            mgf=rsa_padding.MGF1(hashes.SHA256()),
            salt_length=rsa_padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    signing_time = time.perf_counter() - start

    signature_file = BASE_DIR / "signature.bin"
    signature_file.write_bytes(signature)

    print("Digital signature saved:", signature_file.name)

    # Read both files again for verification
    content_to_verify = INPUT_FILE.read_bytes()
    saved_signature = signature_file.read_bytes()

    start = time.perf_counter()

    try:

        public_key.verify(
            saved_signature,
            content_to_verify,
            rsa_padding.PSS(
                mgf=rsa_padding.MGF1(hashes.SHA256()),
                salt_length=rsa_padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        verification_time = time.perf_counter() - start

        print("Signature verification successful!")

        print(f"Signing time: {signing_time:.8f} seconds")
        print(f"Verification time: {verification_time:.8f} seconds")

    except Exception:

        verification_time = time.perf_counter() - start
        print("Signature verification failed!")


# ==========================================
# 4. SHA-256 HASHING
# ==========================================

def sha256_hash():

    data = INPUT_FILE.read_bytes()

    start = time.perf_counter()

    digest = hashlib.sha256(data).hexdigest()

    elapsed_time = time.perf_counter() - start

    print("\nSHA-256 Hash:")
    print(digest)

    print(f"\nHashing time: {elapsed_time:.8f} seconds")


# ==========================================
# 5. PERFORMANCE TESTING AND GRAPHS
# ==========================================

def performance_test():

    print("\nTesting AES performance...")

    # AES supports standard key sizes only:
    # 128, 192 and 256 bits.

    aes_sizes = [128, 192, 256]

    aes_encrypt_times = []
    aes_decrypt_times = []

    test_data = b"This is a performance testing message for AES."

    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(test_data) + padder.finalize()

    for size in aes_sizes:

        key = os.urandom(size // 8)

        cipher = Cipher(
            algorithms.AES(key),
            modes.ECB()
        )

        encrypt_total = 0
        decrypt_total = 0

        encrypted = None

        # Repeat operations to get more stable timing results
        for _ in range(1000):

            encryptor = cipher.encryptor()

            start = time.perf_counter()

            encrypted = (
                encryptor.update(padded_data) + encryptor.finalize()
            )

            encrypt_total += time.perf_counter() - start

            decryptor = cipher.decryptor()

            start = time.perf_counter()

            decrypted = (
                decryptor.update(encrypted) + decryptor.finalize()
            )

            decrypt_total += time.perf_counter() - start

        avg_encrypt = encrypt_total / 1000
        avg_decrypt = decrypt_total / 1000

        aes_encrypt_times.append(avg_encrypt)
        aes_decrypt_times.append(avg_decrypt)

        print(
            f"AES-{size}: Encryption = {avg_encrypt:.8f} seconds, "
            f"Decryption = {avg_decrypt:.8f} seconds"
        )

    # AES graph
    plt.figure()

    plt.plot(
        aes_sizes,
        aes_encrypt_times,
        marker="o",
        label="Encryption"
    )

    plt.plot(
        aes_sizes,
        aes_decrypt_times,
        marker="s",
        label="Decryption"
    )

    plt.xlabel("AES Key Size (bits)")
    plt.ylabel("Average Execution Time (seconds)")
    plt.title("AES Performance Comparison")
    plt.legend()
    plt.grid(True)

    plt.savefig(GRAPH_DIR / "aes_performance.png")
    plt.close()

    print("\nAES graph saved: graphs/aes_performance.png")

    # ======================================
    # RSA PERFORMANCE
    # ======================================

    print("\nTesting RSA performance...")

    # cryptography requires at least 1024-bit RSA keys.
    rsa_sizes = [1024, 1536, 2048, 3072, 4096]

    rsa_encrypt_times = []
    rsa_decrypt_times = []

    rsa_test_data = b"Lab4"

    for size in rsa_sizes:

        print(f"\nGenerating RSA-{size} key...")

        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=size
        )

        public_key = private_key.public_key()

        encryptor_padding = rsa_padding.OAEP(
            mgf=rsa_padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )

        encrypted = public_key.encrypt(
            rsa_test_data,
            encryptor_padding
        )

        decryptor_padding = rsa_padding.OAEP(
            mgf=rsa_padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )

        encrypt_total = 0
        decrypt_total = 0

        # Repeat operations to get average execution times
        for _ in range(20):

            start = time.perf_counter()

            encrypted = public_key.encrypt(
                rsa_test_data,
                encryptor_padding
            )

            encrypt_total += time.perf_counter() - start

            start = time.perf_counter()

            decrypted = private_key.decrypt(
                encrypted,
                decryptor_padding
            )

            decrypt_total += time.perf_counter() - start

        avg_encrypt = encrypt_total / 20
        avg_decrypt = decrypt_total / 20

        rsa_encrypt_times.append(avg_encrypt)
        rsa_decrypt_times.append(avg_decrypt)

        print(
            f"RSA-{size}: Encryption = {avg_encrypt:.8f} seconds, "
            f"Decryption = {avg_decrypt:.8f} seconds"
        )

    # RSA graph
    plt.figure()

    plt.plot(
        rsa_sizes,
        rsa_encrypt_times,
        marker="o",
        label="Encryption"
    )

    plt.plot(
        rsa_sizes,
        rsa_decrypt_times,
        marker="s",
        label="Decryption"
    )

    plt.xlabel("RSA Key Size (bits)")
    plt.ylabel("Average Execution Time (seconds)")
    plt.title("RSA Performance Comparison")
    plt.legend()
    plt.grid(True)

    plt.savefig(GRAPH_DIR / "rsa_performance.png")
    plt.close()

    print("\nRSA graph saved: graphs/rsa_performance.png")

    print("\nPerformance testing completed successfully!")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    if not INPUT_FILE.exists():
        print("Error: message.txt not found.")
        return

    generate_keys()

    while True:

        print("\n========== LAB 4 CRYPTOGRAPHY ==========")
        print("1. AES Encryption and Decryption")
        print("2. RSA Encryption and Decryption")
        print("3. RSA Digital Signature")
        print("4. SHA-256 Hashing")
        print("5. Execution Time and Graphs")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":
                aes_operation()

            elif choice == "2":
                rsa_operation()

            elif choice == "3":
                rsa_signature()

            elif choice == "4":
                sha256_hash()

            elif choice == "5":
                performance_test()

            elif choice == "6":
                print("Exiting Lab 4 program. Goodbye!")
                break

            else:
                print("Invalid choice. Please select 1-6.")

        except Exception as error:

            print("\nAn error occurred:", error)
            print("Please check your input and files.")


if __name__ == "__main__":
    main()


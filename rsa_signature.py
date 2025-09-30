# Install required package before running:
#   pip install sympy

import hashlib
from sympy import randprime
from math import gcd

# Function to generate a random large prime number of given bit length
def generate_large_prime(bits=512):
    start = 2**(bits - 1)
    end = 2**bits - 1
    return randprime(start, end)

# Extended Euclidean Algorithm to compute GCD and coefficients
def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

# Function to compute modular inverse of e mod phi
def mod_inverse(e, phi):
    gcd_val, x, _ = extended_gcd(e, phi)
    if gcd_val != 1:
        raise ValueError("Modular inverse does not exist.")
    return x % phi

# RSA Key Generation
def generate_keys(bits=512):
    # Generate two large distinct primes
    p = generate_large_prime(bits)
    q = generate_large_prime(bits)
    while q == p:
        q = generate_large_prime(bits)

    # Compute modulus n and Euler’s totient phi
    n = p * q
    phi = (p - 1) * (q - 1)

    # Choose public exponent e (commonly 65537)
    e = 65537
    if gcd(e, phi) != 1:
        # Fallback if e and phi are not coprime
        e = 3
        while gcd(e, phi) != 1:
            e += 2

    # Compute private exponent d
    d = mod_inverse(e, phi)

    # Return public and private keys
    return (n, e), (n, d)

# Function to hash a message using SHA-256 and return integer value
def hash_message_sha256(message):
    message_bytes = message.encode('utf-8')
    hash_bytes = hashlib.sha256(message_bytes).digest()
    return int.from_bytes(hash_bytes, byteorder='big')

# Function to sign a message using private key
def sign(message, private_key):
    n, d = private_key
    message_hash = hash_message_sha256(message)

    # Ensure hash fits in modulus size
    if message_hash >= n:
        raise ValueError("Hash too large for key size. Use larger primes.")

    # Signature = hash^d mod n
    signature = pow(message_hash, d, n)
    return signature

# Function to verify a digital signature using public key
def verify(message, signature, public_key):
    n, e = public_key
    message_hash = hash_message_sha256(message)

    # Recompute hash from signature: (signature^e mod n)
    hash_from_signature = pow(signature, e, n)

    # Valid if recomputed hash matches original message hash
    return message_hash == hash_from_signature

# Main Program
if __name__ == "__main__":
    print("Generating RSA keys (this may take a few seconds)...")
    public_key, private_key = generate_keys(bits=512)  # 512-bit primes => ~1024-bit modulus
    print("Keys generated.")

    # Input message from user
    message = input("Enter the message to sign: ")

    # Generate signature
    signature = sign(message, private_key)
    print(f"Signature (integer): {signature}")

    # Verify the signature on original message
    valid = verify(message, signature, public_key)
    print(f"Signature valid? {valid}")

    # Try verifying with a tampered message
    tampered_message = input("Enter a message to verify signature against (try tampering): ")
    valid_tampered = verify(tampered_message, signature, public_key)
    print(f"Signature valid on tampered message? {valid_tampered}")

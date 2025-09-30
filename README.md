# RSA-based Digital Signature System

## Overview

This project implements a simple **RSA-based digital signature system** in Python.
It demonstrates how public key cryptography can be used to ensure **authenticity** and **integrity** of messages by signing with a private key and verifying with a public key.

**Note:** This implementation directly signs the SHA-256 hash of a message without padding. In real-world systems, secure padding schemes such as **PKCS#1 v1.5** or **RSA-PSS** must be used.

---

## Features

* RSA key generation using large random primes.
* Hashing of messages using SHA-256.
* Signing with the **private key**.
* Verifying with the **public key**.
* Demonstration of signature failure on a tampered message.

---

## How it Works

1. **Key Generation**

   * Two large prime numbers `p` and `q` are generated.
   * Modulus `n = p * q` and Euler’s totient `φ(n) = (p-1)(q-1)` are computed.
   * Public exponent `e` is chosen (commonly 65537).
   * Private exponent `d` is calculated as the modular inverse of `e mod φ(n)`.
   * Public key = `(n, e)`
   * Private key = `(n, d)`

2. **Message Hashing**

   * The input message is hashed with **SHA-256**.
   * Hash is converted into an integer for signing.

3. **Signing**

   * The signature is computed as:

     ```
     signature = (hash ^ d) mod n
     ```

4. **Verification**

   * Verifier computes:

     ```
     hash_from_signature = (signature ^ e) mod n
     ```
   * If this matches the SHA-256 hash of the original message, the signature is **valid**.

---

## Running the Program

1. Install requirements (only `sympy` is needed for prime generation):

   ```bash
   pip install sympy
   ```
2. Run the program:

   ```bash
   python rsa_signature.py
   ```
3. Enter a message to sign.
4. Enter a second message (tampered or not) to test verification.

---

## Example Run

```
Generating RSA keys (this may take a few seconds)...
Keys generated.
Enter the message to sign: hello world
Signature (integer): 7563940499282...
Signature valid? True
Enter a message to verify signature against (try tampering): hello mars
Signature valid on tampered message? False
```

---

## Files

* `rsa_signature.py` → Main program containing RSA implementation.
* `README.md` → This documentation.

---

## Educational Notes

* This project demonstrates the basic math behind RSA signatures.
* In **real cryptography**, always use a standard library (e.g., `cryptography` in Python).
* Real systems use **padding + randomness** to prevent signature forgery attacks.

---

---
title: "TryHackMe: W1seGuy"
subtitle: "TryHackMe · Crypto · XOR"
date: 2026-12-04T12:00:00+01:00
description: "A five-character XOR key, a known flag format, and a short Python script. Recovering the key with a known-plaintext attack."
tags: ["thm", "tryhackme", "crypto", "xor", "python"]
aliases: ["/posts/tryhackme-w1seguy/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | TryHackMe |
| **Category** | Crypto |
| **Difficulty** | Easy |
| **Skills** | XOR, known-plaintext attack, Python |

## Overview

W1seGuy gives you a Python source file and a service. The service XORs the flag with a random five-character key and sends you the hex output. You have to send the key back to get the second flag.

The mistake in the code is simple: the key is short and the plaintext format is known.

## The code

The important part of the source looked like this:

```python
res = ''.join(random.choices(string.ascii_letters + string.digits, k=5))
key = str(res)
hex_encoded = setup(server, key)
send_message(server, "This XOR encoded text has flag 1: " + hex_encoded + "\n")
```

The key is five characters from `a-zA-Z0-9`. The flag is the plaintext being XORed.

## Recovering the key

We know the flag starts with `THM{` and ends with `}`.

XOR is reversible: `plaintext ^ key = ciphertext`, so `ciphertext ^ plaintext = key`.

I unhexlified the ciphertext and used the known start and end to recover the 5 bytes of the key:

```python
import binascii

hex_encoded_message = input("Tell me the hex to brute-force >> ")
encrypted_bytes = binascii.unhexlify(hex_encoded_message)

known_plaintext_start = "THM{"
known_plaintext_end = "}"

key = [encrypted_bytes[i] ^ ord(known_plaintext_start[i])
       for i in range(len(known_plaintext_start))]

key.append(encrypted_bytes[-1] ^ ord(known_plaintext_end))

key = ''.join(chr(k) for k in key)
print("Recovered key:", key)
```

With the key recovered, I decrypted the full message by repeating the key over the ciphertext:

```python
def xor_decrypt(hex_string, key):
    data = binascii.unhexlify(hex_string)
    repeated = (key * (len(data) // len(key) + 1))[:len(data)]
    return bytes([b ^ ord(repeated[i]) for i, b in enumerate(data)]).decode()
```

That gave the first flag and the key. I connected to the service again, sent the key when it asked, and it returned the second flag.

## Why this works

XOR with a short repeating key is not encryption. Once you know part of the plaintext, you know part of the key. Here the flag format gave us five known bytes, which is the entire key.

## What I take from it

- If a crypto challenge uses XOR and you know the format of the plaintext, start with a known-plaintext attack.
- Repeating-key XOR can also be broken with frequency analysis, even without a known plaintext.
- Never build "encryption" from XOR and a short key. Use a library with authenticated encryption.

## What I'd do differently next time

I would try the known-plaintext step first instead of considering brute force. Once you see `THM{` and `}`, the key is usually obvious.

Room: [TryHackMe — W1seGuy](https://tryhackme.com/)

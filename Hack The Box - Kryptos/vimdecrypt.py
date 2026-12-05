#!/usr/bin/env python3
import sys
from argparse import ArgumentParser
def xor(data: bytes, key: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(data, key))

def main(file_path: str,plaintext_enc: str):

    plaintext_enc = plaintext_enc.encode("utf-8")

    if len(plaintext_enc) != 8:
        print(f"[-] Error: El texto plano debe tener exactamente 8 bytes (tiene {len(plaintext_enc)}).")
        sys.exit(1)

    with open(file_path, "rb") as f:
        data = f.read(64)# Leemos los primeros 64 bytes (8 bloques de 8 bytes) donde el keystream se repite

    key = xor(data[:8], plaintext_enc)
    decrypted = b"".join(xor(data[i:i+8], key) for i in range(0, len(data), 8))

    print("[+] Descifrado (primeros 64 bytes):\n")
    print(decrypted.decode("utf-8", errors="replace"))

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("-f", "--file", help="Archivo con texto cifrado sin VimCrypt~02!", required=True)
    parser.add_argument("-p", "--plaintext", help="Texto plano a probar", required=True)
    args = parser.parse_args()
    main(args.file,args.plaintext)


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

    '''
    Se aplica XOR usando exactamente la misma clave (key) de 8 bytes en cada bloque porque el fallo de VimCrypt~02! provoca que 
    los primeros 8 bloques de 8 bytes del archivo estén cifrados con la misma máscara (keystream) repetida 8 veces.
    La operación matemática XOR es simétrica y reversible: la misma máscara que se usó para "bloquear" (cifrar) cada bloque de 8 bytes 
    es la que sirve para "desbloquearlo" (descifrarlo).

    1. range(0, len(data), 8) genera los puntos de inicio de cada bloque:
        Como len(data) es 64, ese rango produce los números 0, 8, 16, 24, 32, 40, 48, 56 (saltando de 8 en 8).
    2. data[i:i+8] recorta un bloque de 8 bytes en cada vuelta:
	    • Cuando i = 0, toma data[0:8] (Bloque 1).
	    • Cuando i = 8, toma data[8:16] (Bloque 2).
	    • ...y así sucesivamente hasta data[56:64] (Bloque 8).
    3. xor(data[i:i+8], key) aplica la misma máscara a cada trozo:
	    • En el Bloque 1 (i = 0), aplica XOR entre data[0:8] y key. Esto simplemente devuelve los 8 bytes de plaintext que ya es conocido, 
          sirviendo para comprobar que todo empieza bien.
	    • En los Bloques 2 al 8 (i = 8 hasta 56), aplica XOR entre esos bloques cifrados y la misma key, 
          revelando el texto original oculto de esos 56 bytes restantes.
    4. b"".join(...) vuelve a pegar los 8 trozos descifrados:
        Une los 8 bloques de 8 bytes resultantes en una sola cadena de bytes continua de 64 bytes para que puedas leerla de una vez.
    '''
    decrypted = b"".join(xor(data[i:i+8], key) for i in range(0, len(data), 8))

    print("[+] Descifrado (primeros 64 bytes):\n")
    print(decrypted.decode("utf-8", errors="replace"))

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("-f", "--file", help="Archivo con texto cifrado sin VimCrypt~02!", required=True)
    parser.add_argument("-p", "--plaintext", help="Texto plano a probar", required=True)
    args = parser.parse_args()
    main(args.file,args.plaintext)


'''
import sys

if len(sys.argv) != 3:
    print(f"[-] Usage: {sys.argv[0]} <encrypted file> <plaintext>")
    sys.exit(1)

file_path = sys.argv[1]
plaintext = sys.argv[2].encode("utf-8")

def xor(data_bytes, key_bytes):
    return bytes([a ^ b for a, b in zip(data_bytes, key_bytes)])

with open(file_path, "rb") as f:
    temp = f.read(28)  # Salta la cabecera de VimCrypt~02!

    block1 = f.read(8)
    block2 = f.read(8)
    block3 = f.read(8)
    block4 = f.read(8)

key = xor(block1, plaintext)

final = b""
final += xor(block1, key)
final += xor(block2, key)
final += xor(block3, key)
final += xor(block4, key)

print("[+] Decrypted:\n")
print(final.decode("utf-8", errors="replace"))
'''
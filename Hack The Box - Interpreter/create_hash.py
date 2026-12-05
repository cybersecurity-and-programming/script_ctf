import base64
import sys
from argparse import ArgumentParser

def main(hash_code: str, salt_len: int, iteraciones: int) -> None:
    try:
        # Decodifica controlando posibles errores de padding o caracteres inválidos
        raw = base64.b64decode(hash_code)
    except binascii.Error as e:
        print(f"Error de Base64: El hash proporcionado tiene caracteres inválidos o un padding incorrecto. Detalle: {e}", file=sys.stderr)
        sys.exit(1)

    if len(raw) < salt_len:
        print(f"Error: La longitud del sal ({salt_len}) es mayor que el hash decodificado ({len(raw)} bytes).", file=sys.stderr)
        sys.exit(1)

    salt = raw[:salt_len]
    dk = raw[salt_len:]

    print(f"decoded total : {len(raw)} bytes  (salt {len(salt)} + dk {len(dk)})", file=sys.stderr)
    print(f"sha256:{iteraciones}:{base64.b64encode(salt).decode()}:{base64.b64encode(dk).decode()}")

if __name__ == "__main__":
    parser = ArgumentParser(description="Herramienta para formatear hashes codificados en Base64 para Hashcat/John the Ripper.")
    parser.add_argument("-hs", "--hash-code", help="Hash Base64 a convertir", required=True)
    parser.add_argument("-sl", "--salt-len", help="Longitud del salt en bytes (por defecto: 8)", type=int, default=8)
    parser.add_argument("-i", "--iteraciones", help="Número de iteraciones (por defecto: 600000)", type=int, default=600000)

    args = parser.parse_args()
    main(args.hash_code, args.salt_len, args.iteraciones)

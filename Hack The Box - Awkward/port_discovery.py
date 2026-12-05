#!/usr/bin/python3
import re,signal,sys,requests

def exit_handler(sig,frame):
    print("\n[!] Saliendo de la aplicación...")
    sys.exit(1)
signal.signal(signal.SIGINT, exit_handler)
def discovery_port():
    try:
        for port in range(1, 65536):
            r = requests.get(f'http://hat-valley.htb/api/store-status?url="http://localhost:{port}"')
            if len(r.text) > 0:
                print(f"Puerto encontrado --> {port}")
    except requests.exceptions.RequestException as e:
            print(f"[!] Se ha producido un error al realizar la solicitud")

if __name__ == '__main__':
    discovery_port()
    

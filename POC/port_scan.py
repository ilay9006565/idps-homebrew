import socket
from concurrent.futures import ThreadPoolExecutor

TARGET = "127.0.0.1"
PORTS = range(1, 1025)

def scan_port(port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((TARGET, port))
    if result == 0:
        print(f"[+] Port {port} is OPEN")

    sock.close()

with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port, PORTS)

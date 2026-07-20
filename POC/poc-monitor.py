from scapy.all import sniff ,IP, TCP
from collections import defaultdict
import time

ports = defaultdict(set)
timestamps = defaultdict(list)

WINDOW = 10      # seconds
THRESHOLD = 20   # unique ports

def packet(pkt):
    if IP in pkt and TCP in pkt:
        src = pkt[IP].src
        port = pkt[TCP].dport

        now = time.time()

        ports[src].add(port)
        timestamps[src].append(now)

        timestamps[src] = [
            t for t in timestamps[src]
            if now - t < WINDOW
        ]

        if len(ports[src]) > THRESHOLD:
            print(f"[!] Possible port scan from {src}")

sniff(prn=packet, store=False)

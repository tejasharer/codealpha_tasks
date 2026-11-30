#!/usr/bin/env python3
"""
CodeAlpha Task 1 - Basic Network Sniffer
Capture packets on an interface you own or are authorized to monitor.
Requires: Python 3, scapy (pip install scapy)
Linux may require sudo/root privileges. Windows may require Npcap.
"""
import argparse
from datetime import datetime
from scapy.all import sniff, IP, IPv6, TCP, UDP, ICMP, DNS, Raw

def describe(pkt):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    src = dst = "N/A"
    if IP in pkt:
        src, dst = pkt[IP].src, pkt[IP].dst
    elif IPv6 in pkt:
        src, dst = pkt[IPv6].src, pkt[IPv6].dst

    if TCP in pkt:
        proto = f"TCP {pkt[TCP].sport}->{pkt[TCP].dport}"
    elif UDP in pkt:
        proto = f"UDP {pkt[UDP].sport}->{pkt[UDP].dport}"
    elif ICMP in pkt:
        proto = "ICMP"
    elif DNS in pkt:
        proto = "DNS"
    else:
        proto = pkt.lastlayer().name

    payload_preview = ""
    if Raw in pkt:
        # Avoid printing full payloads; show only a short, sanitized preview.
        raw = bytes(pkt[Raw].load[:32])
        payload_preview = raw.hex(" ")

    print(f"[{timestamp}] {proto:18} {src:>39} -> {dst:<39}")
    if payload_preview:
        print(f"    payload preview (first 32 bytes, hex): {payload_preview}")

def main():
    parser = argparse.ArgumentParser(description="Authorized network packet sniffer")
    parser.add_argument("-i", "--interface", help="Interface name (default: Scapy default)")
    parser.add_argument("-c", "--count", type=int, default=30, help="Number of packets (default: 30)")
    parser.add_argument("-f", "--filter", default="ip or ip6", help='BPF filter (default: "ip or ip6")')
    args = parser.parse_args()

    print("CodeAlpha Task 1 - Basic Network Sniffer")
    print("Use only on networks/devices you own or have permission to monitor.")
    print(f"Capturing up to {args.count} packets; filter={args.filter!r}")
    sniff(iface=args.interface, prn=describe, store=False, count=args.count, filter=args.filter)

if __name__ == "__main__":
    main()

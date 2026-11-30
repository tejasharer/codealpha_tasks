# Task 1 — Basic Network Sniffer

## Objective
Capture a limited number of packets on an interface you own or are authorized to monitor and display timestamp, source/destination IP, protocol, ports, and a short payload preview.

## Setup
```bash
python -m pip install -r requirements.txt
```
Linux/Kali:
```bash
sudo python3 network_sniffer.py -i eth0 -c 30
```
Replace `eth0` with the correct interface (`ip -br link` shows interfaces). To capture DNS only:
```bash
sudo python3 network_sniffer.py -i eth0 -c 30 -f "udp port 53"
```
Windows: install Npcap, open Command Prompt as Administrator, identify the interface in Scapy, then run the script with its interface name.

## What it demonstrates
- Packet capture using Scapy
- IPv4/IPv6 source and destination inspection
- TCP, UDP and ICMP identification
- Limited hexadecimal payload preview

## Safety
Only capture traffic on your own lab or with explicit permission. Do not capture credentials or inspect other people's traffic. The script limits packet count and does not save packet payloads.

## Evidence to collect
1. Screenshot of the command and successful packet output.
2. Screenshot showing the interface name used.
3. Briefly explain one TCP packet and one UDP packet observed.

## Limitations
This is a learning sniffer, not a full protocol analyzer. HTTPS payloads are encrypted and will not reveal readable application content.

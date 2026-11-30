# Task 4 — Network Intrusion Detection System (Snort)

## Objective
Configure Snort to inspect traffic in an authorized lab and generate alerts using a small set of local rules.

## Important
This package provides starter local rules and a configuration checklist. Snort installation, interface selection, HOME_NET tuning, and live validation must be completed on your machine. These rules are educational indicators, not a complete production IDS.

## Kali / Debian setup (Snort 2 syntax)
```bash
sudo apt update
sudo apt install snort
snort -V
```
During installation, set HOME_NET to your lab subnet (for example, use the actual subnet shown by `ip -4 addr`; do not copy an example blindly).

Copy `local.rules` into the Snort rules directory (commonly `/etc/snort/rules/`) and ensure `snort.conf` includes:
```text
include $RULE_PATH/local.rules
```
Set `ipvar HOME_NET` to your lab subnet and `ipvar EXTERNAL_NET` to `any` or an appropriate network definition, following your installed Snort version's config.

## Validate configuration
```bash
sudo snort -T -c /etc/snort/snort.conf
```
If your package uses a different config path, locate it with `dpkg -L snort | grep snort.conf`.

## Run in IDS console mode
```bash
sudo snort -i eth0 -A console -q -c /etc/snort/snort.conf
```
Replace `eth0` with the authorized lab interface. In another lab terminal, generate benign test traffic such as:
```bash
ping -c 3 <your-lab-gateway-ip>
```
An ICMP alert may appear depending on direction and network placement. Do not generate traffic against systems you do not own or have permission to test.

## Rule descriptions
- SID 1000001: ICMP echo request indicator.
- SID 1000002: TCP SYN packet indicator; may be noisy on normal networks.
- SID 1000003: DNS query indicator from HOME_NET.

## Evidence to collect
1. `snort -T` successful validation output.
2. Snort running on the selected lab interface.
3. A benign lab test and corresponding alert, if observed.
4. Explain that rules require tuning and can produce false positives.

## Limitations
A few signatures do not provide full intrusion detection, automated blocking, or incident response. Snort is a detection/alerting tool here; review alerts and investigate them safely.

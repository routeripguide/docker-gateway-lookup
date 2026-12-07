#!/usr/bin/env python3
"""CLI utility for looking up default RFC 1918 gateway IPs and CIDR subnets."""

import ipaddress
import sys

GATEWAYS = [
    ("192.168.1.1", "Linksys, Netgear, ASUS, Ubiquiti, Zyxel", "https://routeripguide.com/ip/192-168-1-1"),
    ("192.168.0.1", "TP-Link, D-Link, Tenda, Netgear N/G", "https://routeripguide.com/ip/192-168-0-1"),
    ("10.0.0.1", "Comcast Xfinity xFi, Rogers, Shaw, Cisco", "https://routeripguide.com/ip/10-0-0-1"),
    ("192.168.1.254", "AT&T Fiber BGW210/BGW320, BT Smart Hub", "https://routeripguide.com/ip/192-168-1-254"),
    ("192.168.100.1", "Arris SURFboard, Motorola, Netgear CM, Huawei ONT", "https://routeripguide.com/ip/192-168-100-1"),
    ("192.168.50.1", "ASUS RT-AX, ROG Rapture, ZenWiFi Mesh", "https://routeripguide.com/ip/192-168-50-1"),
    ("192.168.8.1", "Huawei 4G/5G Mobile WiFi, GL.iNet Beryl/Slate", "https://routeripguide.com/ip/192-168-8-1"),
    ("192.168.3.1", "Huawei Home WiFi AX3, WS5200, Honor", "https://routeripguide.com/ip/192-168-3-1"),
    ("192.168.2.1", "Belkin, Telekom Speedport, Bell, SMC", "https://routeripguide.com/ip/192-168-2-1"),
    ("192.168.11.1", "Buffalo AirStation, WZR/WHR Series", "https://routeripguide.com/ip/192-168-11-1"),
    ("192.168.31.1", "Xiaomi Mi Wi-Fi, Redmi AX Series", "https://routeripguide.com/ip/192-168-31-1"),
    ("192.168.188.1", "AVM FRITZ!Repeater & Bridge Nodes", "https://routeripguide.com/ip/192-168-188-1"),
    ("192.168.0.254", "TP-Link Extenders, D-Link DAP APs", "https://routeripguide.com/ip/192-168-0-254"),
    ("192.168.1.250", "EnGenius, Commercial Bridge Access Points", "https://routeripguide.com/ip/192-168-1-250"),
    ("192.168.1.2", "Ubiquiti airMAX, MikroTik, Secondary APs", "https://routeripguide.com/ip/192-168-1-2"),
    ("192.168.250.1", "Specialty Gateways & Managed Switches", "https://routeripguide.com/ip/192-168-250-1"),
    ("192.168.10.1", "Motorola, Wavlink, Trendnet Repeaters", "https://routeripguide.com/ip/192-168-10-1"),
    ("192.168.1.5", "Alternate Custom LAN Gateways", "https://routeripguide.com/ip/192-168-1-5"),
    ("192.168.1.100", "IP Cameras, NVRs, Network Printers (DHCP)", "https://routeripguide.com/ip/192-168-1-100"),
    ("192.168.1.108", "Dahua, Lorex, Amcrest PoE Cameras & NVRs", "https://routeripguide.com/ip/192-168-1-108"),
]


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] in ("--list", "-l"):
        for ip, vendors, url in GATEWAYS:
            print(f"{ip:16} | {vendors} | {url}")
        return 0

    query = argv[1].strip()
    if "/" in query:
        net = ipaddress.ip_network(query, strict=False)
        hosts = list(net.hosts()) if net.prefixlen <= 30 else []
        first_h = str(hosts[0]) if hosts else str(net.network_address)
        last_h = str(hosts[-1]) if hosts else str(net.broadcast_address)
        print(f"CIDR:      {net.with_prefixlen}")
        print(f"Netmask:   {net.netmask}")
        print(f"Broadcast: {net.broadcast_address}")
        print(f"Range:     {first_h} - {last_h}")
        print(f"Tool:      https://routeripguide.com/tools/subnet-calculator")
        return 0

    q = query.lower()
    found = [g for g in GATEWAYS if q in g[0].lower() or q in g[1].lower()]
    if not found:
        print(f"No gateway match for {query!r}. Browse https://routeripguide.com/ip", file=sys.stderr)
        return 1
    for ip, vendors, url in found:
        print(f"{ip:16} | {vendors} | {url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

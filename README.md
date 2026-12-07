# routeripguide/gateway-lookup

Lightweight Alpine + Python CLI container (`docker run --rm routeripguide/gateway-lookup`) for checking RFC 1918 private gateway assignments, calculating IPv4 CIDR subnet boundaries, and inspecting isolated local router vs. modem address scopes from CI runners or terminal shells.

## Quick Start

```bash
# Search gateway defaults by vendor or IPv4 prefix
docker run --rm routeripguide/gateway-lookup 192.168.0.1
docker run --rm routeripguide/gateway-lookup 192.168.100.1

# Compute IPv4 CIDR network, mask, and usable host range
docker run --rm routeripguide/gateway-lookup 192.168.1.1/24
```

## Example CIDR Output

```text
CIDR:      192.168.1.1/24
Netmask:   255.255.255.0
Broadcast: 192.168.1.255
Range:     192.168.1.1 - 192.168.1.254
```

## Separating Router Subnets from Upstream Modem Bridges

When scripting home-lab provisioning or troubleshooting isolated local containers, keep downstream router interfaces separated cleanly from bridged carrier hardware:

- **Consumer Wi-Fi LAN Gateways (`192.168.0.0/24`):** On TP-Link, D-Link, and Tenda access hardware configured for `192.168.0.1`, partition dynamic client DHCP allocations away from persistent static containers or print queues; verify port reachability or credential steps using the [192.168.0.1 login](https://routeripguide.com/ip/192-168-0-1) diagnostic checklist.
- **DOCSIS Cable Modems & Optical Bridges (`192.168.100.0/24`):** Upstream bridged modems and fiber ONT telemetry interfaces commonly run independently on `192.168.100.1`. Keep internal LAN subnets isolated from `192.168.100.0/24` and inspect signal metrics cleanly via the [192.168.100.1 login](https://routeripguide.com/ip/192-168-100-1) reference without creating overlapping local routes.

## Container Metadata

- **Base Image:** `python:3.12-alpine`
- **Network Access Required:** None (all gateway definitions and CIDR bitmask logic run strictly offline inside the container)
- **License:** MIT

# Networking labs

Four small troubleshooting exercises for L1 network support. Start with the symptom, predict what should happen, then check one hop at a time.

| Lab | Starting question | What to inspect |
| --- | --- | --- |
| [01 · Inter-VLAN routing](01-vlans.md) | Why can one PC reach its gateway while the other cannot? | Access ports, trunks and subinterfaces |
| [02 · OSPF and BGP](02-routing.md) | Why is a route missing when both peers are up? | Exact prefixes and the return path |
| [03 · Cisco wireless](03-wireless.md) | Why can a client join Wi-Fi but get no lease? | AP registration, VLAN mapping and DHCP |
| [04 · Wireshark](04-wireshark.md) | Is DNS slow, or did the name fail to resolve? | A [six-frame practice capture](dns-lab.pcap) |

The first three are lab designs with expected checks, not production configurations or measured device results. The fourth uses synthetic traffic that can be rebuilt offline with [Python](make_capture.py). No personal packet captures are included.

For a lab run, record the device or simulator version, symptom, first failing check, change and retest. Keep passwords and real device identifiers out of screenshots.

[Palepu Chandrashekar](https://www.linkedin.com/in/palepu-chandrashekar-7a2854396/)

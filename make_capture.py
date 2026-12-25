"""Build six synthetic DNS frames offline using only the Python standard library."""
from pathlib import Path
from struct import pack, unpack
from ipaddress import IPv4Address

def checksum(data):
    data += bytes(len(data) % 2)
    total = sum(unpack(f"!{len(data)//2}H", data))
    while total >> 16:
        total = (total & 65535) + (total >> 16)
    return 65535 - total

client = IPv4Address("192.0.2.10").packed
server = IPv4Address("192.0.2.53").packed
a = bytes.fromhex("020000000010")
b = bytes.fromhex("020000000053")

def frame(tx, label, response, missing):
    name = b"".join(bytes([len(x)]) + x for x in (label, b"example")) + b"\0"
    answer = response and not missing
    flags = (0x8183 if missing else 0x8180) if response else 0x0100
    dns = pack("!6H", tx, flags, 1, int(answer), 0, 0) + name + pack("!HH", 1, 1)
    if answer:
        dns += pack("!HHHIH", 0xc00c, 1, 1, 60, 4) + IPv4Address("198.51.100.20").packed
    src, dst, sport, dport, eth = client, server, 50000 + tx, 53, b+a
    if response:
        src, dst, sport, dport, eth = dst, src, dport, sport, a+b
    length = len(dns) + 8
    head = pack("!HHH", sport, dport, length)
    pseudo = src + dst + pack("!BBH", 0, 17, length)
    check = checksum(pseudo + head + bytes(2) + dns) or 65535
    udp = head + pack("!H", check) + dns
    ip = pack("!BBHHHBBH", 69, 0, length+20, 2*tx+response, 0, 64, 17, 0) + src + dst
    ip = ip[:10] + pack("!H", checksum(ip)) + ip[12:]
    assert checksum(ip) == checksum(pseudo + udp) == 0
    return eth + b"\x08\x00" + ip + udp

with Path(__file__).with_name("dns-lab.pcap").open("wb") as out:
    out.write(pack("<IHHIIII", 0xa1b2c3d4, 2, 4, 0, 0, 65535, 1))
    for tx, label, start, delay in [(1,b"app",0,12000),(2,b"appp",1,8000),(3,b"app",2,420000)]:
        for reply in (False, True):
            data = frame(tx, label, reply, tx == 2)
            out.write(pack("<IIII", 1700000000+start, delay*reply, len(data), len(data)))
            out.write(data)

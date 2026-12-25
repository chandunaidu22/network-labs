# 01 · Two VLANs, one router link

Can two PCs on different subnets talk through a single physical router interface? Use a 2960 switch and a 1941 router in Packet Tracer. Start with a clean lab.

```mermaid
flowchart TD
 R["R1 · G0/0"] ---|"802.1Q · VLANs 10 and 20"| S["SW1 · G0/1"]
 S ---|"F0/1 · VLAN 10"| A["PC A · 10.10.10.11"]
 S ---|"F0/2 · VLAN 20"| B["PC B · 10.10.20.11"]
```

Set both masks to 255.255.255.0. PC A uses 10.10.10.1 as its default gateway and PC B uses 10.10.20.1.

### SW1

```text
enable
configure terminal
vlan 10
 name STAFF
vlan 20
 name LAB
interface FastEthernet0/1
 switchport mode access
 switchport access vlan 10
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 20
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
end
```

### R1

```text
enable
configure terminal
interface GigabitEthernet0/0
 no shutdown
interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
end
```

### Follow a packet

From PC A, ping its gateway, then PC B. Repeat after ARP has populated. The router should receive a VLAN 10 frame, route the packet and send it back out on VLAN 20.

| Check | Expected observation |
| --- | --- |
| SW1 · `show vlan brief` | F0/1 in 10 and F0/2 in 20 |
| SW1 · `show interfaces trunk` | Both VLANs allowed and forwarding on G0/1 |
| R1 · `show ip route connected` | Both /24 networks connected |

**Fault exercise.** In the simulator only, allow just VLAN 10 on the trunk. PC A should still reach its gateway. PC B should lose access to its own. Check the allowed list before changing any host addresses. Restore `switchport trunk allowed vlan 10,20` on SW1 G0/1 and repeat both tests.

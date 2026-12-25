# 02 · Where did the prefix go?

Use three clean IOS routers with OSPFv2 and eBGP support. R2 is the boundary. Advertise only the two loopbacks across the boundary, without broad redistribution.

```mermaid
flowchart LR
 A["R1 · AS 65001 side"] ---|"OSPF area 0 · 10.0.12.0/30"| B["R2 · AS 65001"]
 B ---|"eBGP · 10.0.23.0/30"| C["R3 · AS 65002"]
```

Enter each block in global configuration mode. Use the interface names on your own lab image.

### R1

```text
interface Loopback0
 ip address 192.0.2.1 255.255.255.255
interface GigabitEthernet0/0
 ip address 10.0.12.1 255.255.255.252
 no shutdown
router ospf 1
 router-id 192.0.2.1
 passive-interface Loopback0
 network 10.0.12.0 0.0.0.3 area 0
 network 192.0.2.1 0.0.0.0 area 0
exit
ip route 198.51.100.3 255.255.255.255 10.0.12.2
end
```

### R2

```text
interface GigabitEthernet0/0
 ip address 10.0.12.2 255.255.255.252
 no shutdown
interface GigabitEthernet0/1
 ip address 10.0.23.1 255.255.255.252
 no shutdown
router ospf 1
 router-id 192.0.2.2
 network 10.0.12.0 0.0.0.3 area 0
router bgp 65001
 neighbor 10.0.23.2 remote-as 65002
 network 192.0.2.1 mask 255.255.255.255
end
```

### R3

```text
interface Loopback0
 ip address 198.51.100.3 255.255.255.255
interface GigabitEthernet0/0
 ip address 10.0.23.2 255.255.255.252
 no shutdown
router bgp 65002
 neighbor 10.0.23.1 remote-as 65001
 network 198.51.100.3 mask 255.255.255.255
end
```

### Expected checks

1. On R2, `show ip ospf neighbor` should show R1 in FULL state. Check for an OSPF route to 192.0.2.1/32.
2. On R2 and R3, `show ip bgp summary` should show a received prefix count once the session has converged. Check R3 for 192.0.2.1/32 and R2 for 198.51.100.3/32.
3. On R1, use extended ping to 198.51.100.3 with source 192.0.2.1. The static route covers the outbound leg. R3 learns the return route through BGP. A default ping may use 10.0.12.1, which R3 does not learn.

**Missing route exercise.** In a fresh copy, replace R2’s BGP network line with `network 192.0.2.0 mask 255.255.255.0`. R2 has a /32, not the matching /24. The peer can stay established while R3 receives no prefix. Restore the /32 and check the return route again.

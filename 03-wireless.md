# 03 · Wi-Fi works, but the client has no address

A practice design based on a Cisco 2500 Series wireless controller, a Catalyst 3750 and two lightweight APs. The addressing below is illustrative. Use compatible lab equipment and centrally switched WLAN traffic.

```mermaid
flowchart TD
 W["WLC · management 10.30.0.2"] ---|"Tagged VLANs 30 and 40"| S["3750 · gateways and DHCP"]
 S ---|"Access VLAN 30"| A["AP 1"]
 S ---|"Access VLAN 30"| B["AP 2"]
 A -. "Lab Wi-Fi" .- C["Client · VLAN 40"]
```

| Network | Gateway on 3750 | Controller interface | DHCP range |
| --- | --- | --- | --- |
| AP management · VLAN 30 | 10.30.0.1/24 | 10.30.0.2 | 10.30.0.21–254 |
| Wireless clients · VLAN 40 | 10.40.0.1/24 | 10.40.0.2 | 10.40.0.21–254 |

### Switch example

Use an isolated lab with no other DHCP server. This example assumes a 3750 with gigabit ports and one controller uplink, without link aggregation. Adapt port names and skip the trunk encapsulation command on fixed 802.1Q switches.

```text
configure terminal
ip routing
vlan 30
 name AP-MGMT
vlan 40
 name WIFI-CLIENTS
interface Vlan30
 ip address 10.30.0.1 255.255.255.0
 no shutdown
interface Vlan40
 ip address 10.40.0.1 255.255.255.0
 no shutdown
interface GigabitEthernet1/0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 30,40
interface range GigabitEthernet1/0/2 - 3
 switchport mode access
 switchport access vlan 30
exit
ip dhcp excluded-address 10.30.0.1 10.30.0.20
ip dhcp excluded-address 10.40.0.1 10.40.0.20
ip dhcp pool AP-MGMT
 network 10.30.0.0 255.255.255.0
 default-router 10.30.0.1
ip dhcp pool WIFI-CLIENTS
 network 10.40.0.0 255.255.255.0
 default-router 10.40.0.1
end
```

### Controller and checks

1. Configure tagged management VLAN 30 and dynamic interface VLAN 40 on the connected controller port. Use the matching gateway in the table. Set the client interface DHCP server to 10.40.0.1.
2. Confirm both APs register with the controller using `show ap summary`. Map a locally secured lab WLAN to the VLAN 40 interface. Keep the passphrase out of the documentation.
3. Connect a test client. Compare the controller client details with `show ip dhcp binding` on the switch. Expect a 10.40.0.x address and reachability to 10.40.0.1.

**Diagnosis.** If both APs register and the client associates but gets no lease, check the WLAN interface mapping, the controller trunk’s VLAN 40 forwarding state, the VLAN 40 SVI and available DHCP addresses. AP registration proves only that the management path works. If the client gets a 10.30.0.x address, check for a management VLAN mapping first.

# 04 · A quick failure and a slow success

Open [dns-lab.pcap](dns-lab.pcap) in Wireshark. The six synthetic frames contain three DNS lookups from 192.0.2.10 to 192.0.2.53. No network connection is needed.

```mermaid
sequenceDiagram
 participant C as Client
 participant D as DNS server
 C->>D: app.example
 D-->>C: A record in 12 ms
 C->>D: appp.example
 D-->>C: NXDOMAIN in 8 ms
 C->>D: app.example
 D-->>C: A record in 420 ms
```

### Work through the trace

1. Filter on `dns`. Pair each query with its response using the transaction ID and UDP ports.
2. Filter on `dns.flags.rcode == 3`. Compare the question in frame 4 with frame 1, one character at a time.
3. Filter on `dns.time > 0.2` to isolate replies taking over 200 ms. Expand Domain Name System and check the answer.

| Frames | Name | Result | Elapsed |
| --- | --- | --- | --- |
| 1–2 | app.example | 198.51.100.20 | 12 ms |
| 3–4 | appp.example | NXDOMAIN | 8 ms |
| 5–6 | app.example | 198.51.100.20 | 420 ms |

**Ticket note.** The failed lookup has an extra “p”. Correct the name and retest before changing DNS settings. Frame 6 is slower but has a valid answer. A single delayed reply does not establish whether the network or the resolver caused the delay.

### Rebuild and verify

Run `python make_capture.py` in this folder to regenerate the sample. It writes only the local capture file. With TShark installed, use the following command.

```text
tshark -r dns-lab.pcap -Y "dns.flags.response == 1" -T fields -e frame.number -e dns.qry.name -e dns.flags.rcode -e dns.time -e dns.a
```

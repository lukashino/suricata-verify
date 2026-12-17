# AF_PACKET IPS with eBPF socket filter bypass on both interfaces

A flow is bypassed by a packet from the client interface; the echo of that
packet then arrives on the server interface, which has the eBPF bypass filter
too. Suricata handles that packet, forwards it and exits cleanly.

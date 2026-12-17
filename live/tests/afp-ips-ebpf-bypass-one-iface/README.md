# AF_PACKET IPS with eBPF socket filter bypass on one interface

Only the client interface of the IPS pair has `bypass` enabled. A flow is
bypassed by a packet from the client interface; the echo of that packet then
arrives on the server interface, which has no bypass. Suricata handles that
packet, forwards it and exits cleanly.

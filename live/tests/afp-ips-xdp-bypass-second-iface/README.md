# AF_PACKET IPS with XDP bypass: both interfaces

A flow is bypassed by a packet from the client interface, then the client and
an echo server exchange 50 more messages. With XDP bypass on both interfaces of
the IPS pair the flow has to be bypassed on both: the packets from the server
must stay in the kernel like the packets from the client.

The test checks `flow_bypassed.local_capture_pkts`, the number of packets of
capture bypassed flows that still reached Suricata.

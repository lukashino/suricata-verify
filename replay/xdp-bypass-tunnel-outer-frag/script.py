from scapy.all import Ether, IP, UDP, GRE, fragment, wrpcap
from scapy.contrib.erspan import ERSPAN_II

# One inner UDP flow in an identified ERSPAN II tunnel. Its first packets
# are small; the next 10 are too large for the 1500 byte MTU between the
# mirror source and the sensor, so the outer IPv4 packet is fragmented
# (VXLAN: RFC 7348 section 4.3 lets intermediate routers fragment).
OMAC = dict(src="00:00:00:00:00:01", dst="00:00:00:00:00:02")
IMAC = dict(src="00:00:00:00:01:01", dst="00:00:00:00:01:02")


def outer(i, payload):
    return IP(src="192.168.1.3", dst="192.168.1.2", id=i) / \
        GRE(seqnum_present=1, seqence_number=i) / ERSPAN_II(session_id=321) / \
        Ether(**IMAC) / IP(src="10.0.0.1", dst="10.1.0.1") / \
        UDP(sport=3001, dport=2000) / payload


pkts = []
for i in range(5):
    pkts.append(Ether(**OMAC) / outer(i + 1, "small"))
for i in range(10):
    for frag in fragment(outer(i + 100, "A" * 1400), fragsize=800):
        pkts.append(Ether(**OMAC) / frag)
wrpcap("input.pcap", pkts)

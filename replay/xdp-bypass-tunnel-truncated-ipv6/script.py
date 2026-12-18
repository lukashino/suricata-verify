from scapy.all import Ether, IP, IPv6, UDP, GRE, raw, wrpcap
from scapy.contrib.erspan import ERSPAN_II

# 5 frames of an identified ERSPAN II tunnel whose mirrored frame was
# truncated (T bit set) 20 bytes into the inner IPv6 header.
OMAC = dict(src="00:00:00:00:00:01", dst="00:00:00:00:00:02")
IMAC = dict(src="00:00:00:00:01:01", dst="00:00:00:00:01:02")

inner = raw(Ether(**IMAC) / IPv6(src="2001:db8::1", dst="2001:db8::2") /
            UDP(sport=1006, dport=2000) / "pxng")[:14 + 20]
pkt = Ether(**OMAC) / IP(src="192.168.1.3", dst="192.168.1.2") / \
    GRE(seqnum_present=1) / ERSPAN_II(session_id=321, t=1) / inner
wrpcap("input.pcap", [pkt] * 5)

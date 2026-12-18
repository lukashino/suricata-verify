from scapy.all import Ether, IP, IPOption, UDP, GRE, wrpcap
from scapy.contrib.erspan import ERSPAN_II

# The client 10.0.0.1 sends two UDP flows to 10.1.0.1, mirrored in an
# identified ERSPAN II tunnel:
# - flow 1, port 34820 -> 2000: the rule bypasses it;
# - flow 2, port 5555 -> 2001: each packet carries a 4 byte IPv4 option
#   (type 0x88 stream id, length 4, value 0x07d0). A parser that assumes a
#   20 byte IPv4 header reads the option as the ports 34820 -> 2000.
OMAC = dict(src="00:00:00:00:00:01", dst="00:00:00:00:00:02")
IMAC = dict(src="00:00:00:00:01:01", dst="00:00:00:00:01:02")


def mirror(inner):
    return Ether(**OMAC) / IP(src="192.168.1.3", dst="192.168.1.2") / \
        GRE(seqnum_present=1) / ERSPAN_II(session_id=321) / Ether(**IMAC) / inner


pkts = []
for i in range(5):
    pkts.append(mirror(IP(src="10.0.0.1", dst="10.1.0.1") /
                       UDP(sport=34820, dport=2000) / "hello"))
for i in range(5):
    pkts.append(mirror(IP(src="10.0.0.1", dst="10.1.0.1",
                          options=[IPOption(b"\x88\x04\x07\xd0")]) /
                       UDP(sport=5555, dport=2001) / "evil"))
wrpcap("input.pcap", pkts)

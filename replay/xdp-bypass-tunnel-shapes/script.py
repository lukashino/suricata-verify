from scapy.all import Ether, IP, IPv6, UDP, GRE, Dot1Q, wrpcap
from scapy.contrib.erspan import ERSPAN_II, ERSPAN_III, ERSPAN_PlatformSpecific
from scapy.layers.vxlan import VXLAN

# 20 packets per inner UDP flow, one flow per tunnel shape.
# The comment gives the length Suricata counts for each inner packet:
# the tunnel packet starts at the ERSPAN header for ERSPAN, and at the
# inner Ethernet header for VXLAN.
N = 20
OMAC = dict(src="00:00:00:00:00:01", dst="00:00:00:00:00:02")
IMAC = dict(src="00:00:00:00:01:01", dst="00:00:00:00:01:02")


def erspan2(inner, vlan=0, en=0):
    return Ether(**OMAC) / IP(src="192.168.1.3", dst="192.168.1.2") / \
        GRE(seqnum_present=1) / ERSPAN_II(session_id=321, vlan=vlan, en=en) / inner


def erspan3(inner, o=0, vlan=0):
    hdr = ERSPAN_III(session_id=322, o=o, vlan=vlan)
    if o:
        hdr = hdr / ERSPAN_PlatformSpecific()
    return Ether(**OMAC) / IP(src="192.168.1.3", dst="192.168.1.2") / \
        GRE(seqnum_present=1, proto=0x22EB) / hdr / inner


def vxlan(inner):
    return Ether(**OMAC) / IP(src="192.168.1.5", dst="192.168.1.4") / \
        UDP(sport=50000, dport=4789) / VXLAN(flags=0x08, vni=4242) / inner


def udp4(sport):
    return Ether(**IMAC) / IP(src="10.0.0.1", dst="10.1.0.1") / \
        UDP(sport=sport, dport=2000) / "pxng"


def udp6(sport):
    return Ether(**IMAC) / IPv6(src="2001:db8::1", dst="2001:db8::2") / \
        UDP(sport=sport, dport=2000) / "pxng"


def udp4_vlan(sport, vlan=100, ethertype=0x8100):
    return Ether(**IMAC, type=ethertype) / Dot1Q(vlan=vlan) / \
        IP(src="10.0.0.1", dst="10.1.0.1") / UDP(sport=sport, dport=2000) / "pxng"


flows = [
    erspan2(udp4(1001)),      # 1001: 8 + 46 = 54
    erspan3(udp4(1002)),      # 1002: 12 + 46 = 58
    erspan3(udp4(1003), o=1),  # 1003: 20 + 46 = 66
    vxlan(udp4(1004)),        # 1004: 46
    vxlan(udp4_vlan(1005)),   # 1005: 50
    erspan2(udp6(1006)),      # 1006: 8 + 66 = 74
    vxlan(udp6(1007)),        # 1007: 66
    erspan2(udp4(1008), vlan=200, en=2),  # 1008: 54, VLAN 200 in the ERSPAN header
    erspan3(udp4(1009), vlan=300),        # 1009: 58, VLAN 300 in the ERSPAN header
    vxlan(udp4_vlan(1010, vlan=400, ethertype=0x88a8)),  # 1010: 50, 802.1ad tag
]

pkts = []
for f in flows:
    pkts += [f] * N
wrpcap("input.pcap", pkts)

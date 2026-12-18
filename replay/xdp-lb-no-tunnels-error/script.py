from scapy.all import Ether, IP, UDP, wrpcap

wrpcap("input.pcap", [Ether(src="00:00:00:00:00:01", dst="00:00:00:00:00:02") /
                      IP(src="10.0.0.1", dst="10.1.0.1") / UDP(sport=1001, dport=2000) / "pxng"] * 10)

# Description

XDP capture bypass of a flow inside an identified ERSPAN II tunnel whose
outer IPv4 packets are fragmented.

XDP must not drop only some fragments of an outer packet: Suricata would
keep the other fragments in defrag trackers until they time out.

# Ticket

https://redmine.openinfosecfoundation.org/issues/7674

# PCAP

Made with script.py: 5 small packets of one inner UDP flow, then 10 large
packets of the same flow, each in 2 outer IPv4 fragments.

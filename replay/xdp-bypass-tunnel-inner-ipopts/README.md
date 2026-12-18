# Description

XDP capture bypass of a flow inside an identified ERSPAN II tunnel must not
drop the packets of another flow whose inner IPv4 header has options.

# Ticket

https://redmine.openinfosecfoundation.org/issues/7674

# PCAP

Made with script.py: 5 packets of the bypassed UDP flow, then 5 packets of
a second UDP flow with an IPv4 option whose bytes equal the ports of the
first flow.

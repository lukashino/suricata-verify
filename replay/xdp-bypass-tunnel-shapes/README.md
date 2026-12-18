# Description

XDP capture bypass of flows inside identified tunnels, one inner UDP flow
per tunnel shape: ERSPAN II, ERSPAN III, ERSPAN III with the platform
specific header, VXLAN, VXLAN with an inner 802.1Q or 802.1ad tag, IPv6
inside ERSPAN II and VXLAN, and ERSPAN II and III with a VLAN in the ERSPAN
header.

Each flow must be capture bypassed, and its byte count must not depend on
whether XDP or Suricata counted a packet: the bytes of an inner packet are
counted from the start of the tunnel packet Suricata decodes (the ERSPAN
header for ERSPAN, the inner Ethernet header for VXLAN).

# Ticket

https://redmine.openinfosecfoundation.org/issues/7674

# PCAP

Made with script.py: 10 UDP flows of 20 packets each.

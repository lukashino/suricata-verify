# Description

Frames of an identified ERSPAN II tunnel whose mirrored frame is truncated
inside the inner IPv6 header must reach Suricata: XDP can't parse them and
must pass them.

# Ticket

https://redmine.openinfosecfoundation.org/issues/7674

# PCAP

Made with script.py: 5 ERSPAN II frames truncated 20 bytes into the inner
IPv6 header.

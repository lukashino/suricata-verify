# Description

The XDP load balancing file ``xdp_lb.bpf`` has no tunnels map, and no
``decoder.tunnels`` are configured: Suricata loads it without logging an
error.

# Ticket

https://redmine.openinfosecfoundation.org/issues/7674

# PCAP

Made with script.py: 10 UDP packets; their
content is not relevant here.

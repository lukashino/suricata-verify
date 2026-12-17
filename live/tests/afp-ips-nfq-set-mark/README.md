# nfq_set_mark with AF_PACKET IPS

A rule with `nfq_set_mark` matches ICMP echo requests forwarded by AF_PACKET
in IPS copy mode. The packets did not come from a queue, so the keyword has
nothing to mark: the pings are forwarded and answered, each one alerts, and
Suricata exits cleanly.

Needs a Suricata built with NFQ support.

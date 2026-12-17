# nfq_set_mark on a pcap

A rule with `nfq_set_mark` matching packets read from a pcap file must leave
`pcap_cnt` of the alert untouched: the alert on the first packet has
`pcap_cnt` 1.

The keyword stores the mark in the NFQ packet variables. They share storage
with the variables of the other capture methods, so on a packet that did not
come from a queue this changed `pcap_cnt` (to 72057594037927937 for packet 1).

Needs a Suricata built with NFQ support.

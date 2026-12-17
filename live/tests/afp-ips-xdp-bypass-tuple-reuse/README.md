# AF_PACKET IPS with XDP bypass: connection reusing a bypassed 5-tuple

A flow is bypassed on both interfaces of the IPS pair and times out. A second
connection then uses the same addresses and ports. Nothing of the first flow
may be left in the XDP flow tables of either interface: the second connection
is a new flow, and the text its server sends alerts.

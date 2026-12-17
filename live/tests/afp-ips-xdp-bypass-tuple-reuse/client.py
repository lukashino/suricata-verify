#!/usr/bin/env python3
"""Two TCP connections with the same addresses and ports, one after the other.

1. The first one sends the bypass marker and is closed. Its flow is bypassed
   and times out.

2. The second one sends the tripwire text, which the server echoes back. The
   first flow is gone, so this one is a new flow that must be inspected.
"""

import socket
import struct
import sys
import time

HOST = "10.200.0.1"
PORT = 7000
SOURCE_PORT = 40000


def recv_exact(sock, n):
    buf = bytearray()
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise EOFError(f"connection closed after {len(buf)}/{n} bytes")
        buf.extend(chunk)
    return bytes(buf)


def connect():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    # Close with a RST, so the source port is free for the second connection.
    s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
    s.settimeout(10)
    s.bind(("", SOURCE_PORT))
    s.connect((HOST, PORT))
    return s


def bypassed_flow():
    s = connect()
    # Two packets from the client interface: the first one triggers the
    # bypass, the second one is the next packet of the flow Suricata sees.
    s.sendall(b"BYPASS")
    s.sendall(b"second")
    recv_exact(s, 12)
    time.sleep(1.0)
    s.sendall(b"x" * 100)
    recv_exact(s, 100)
    s.close()


def new_flow():
    s = connect()
    s.sendall(b"TRIPWIRE")
    recv_exact(s, 8)
    s.close()


def main():
    try:
        bypassed_flow()
        # Wait for the bypassed flow to time out (flow-timeouts.tcp.bypassed).
        time.sleep(15)
        new_flow()
    except Exception as err:  # noqa: BLE001 - surface any failure to the runner
        print(f"ERROR: {err}", file=sys.stderr, flush=True)
        return 1
    print("client OK", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

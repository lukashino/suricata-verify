#!/usr/bin/env python3
"""Sends the bypass marker on one TCP connection and waits for its echo.

The marker goes from the client interface to the server interface, the echo
comes back through the other one: it is the first packet of the bypassed flow
that Suricata sees on the second interface.
"""

import socket
import sys

HOST = "10.200.0.1"
PORT = 7000
MARKER = b"BYPASS"


def main():
    s = socket.create_connection((HOST, PORT), timeout=10)
    s.sendall(MARKER)
    echo = b""
    try:
        while len(echo) < len(MARKER):
            chunk = s.recv(len(MARKER) - len(echo))
            if not chunk:
                break
            echo += chunk
    except OSError as err:
        print(f"ERROR: {err}", file=sys.stderr, flush=True)
        return 1
    if echo != MARKER:
        print(f"ERROR: echo mismatch: {echo!r}", file=sys.stderr, flush=True)
        return 1
    print("client OK", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

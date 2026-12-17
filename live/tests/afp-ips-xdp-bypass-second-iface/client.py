#!/usr/bin/env python3
"""Starts a flow with the bypass marker, then exchanges 50 more messages.

The echo server sends every message back, so after the bypass each round trip
is at least one packet on the client interface and one on the server interface.
"""

import socket
import sys
import time

HOST = "10.200.0.1"
PORT = 7000


def recv_exact(sock, n):
    buf = bytearray()
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise EOFError(f"connection closed after {len(buf)}/{n} bytes")
        buf.extend(chunk)
    return bytes(buf)


def send_and_verify_echo(sock, payload):
    sock.sendall(payload)
    if recv_exact(sock, len(payload)) != payload:
        raise AssertionError("echo mismatch")


def main():
    try:
        with socket.create_connection((HOST, PORT), timeout=10) as s:
            send_and_verify_echo(s, b"BYPASS")
            # Wait a moment for the bypass to be applied.
            time.sleep(1.0)
            for _ in range(50):
                send_and_verify_echo(s, b"x" * 100)
    except Exception as err:  # noqa: BLE001 - surface any failure to the runner
        print(f"ERROR: {err}", file=sys.stderr, flush=True)
        return 1
    print("client OK", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

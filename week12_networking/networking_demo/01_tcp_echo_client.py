import os
import socket

from common import ECHO_PORT, HOST

BUFFER_SIZE = 1024
HELLO = b"hello"


def main() -> None:
    print("01 - TCP echo client")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        print(f"Client PID: {os.getpid()}")
        print(f"Socket fd: {sock.fileno()}")
        print(f"Connecting to {HOST}:{ECHO_PORT}...")
        sock.connect((HOST, ECHO_PORT))
        print(f"Connected from {sock.getsockname()}")
        print(f"Sending {HELLO!r}")
        sock.sendall(HELLO)
        sock.shutdown(socket.SHUT_WR)
        echo = bytearray()
        while chunk := sock.recv(BUFFER_SIZE):
            echo.extend(chunk)
        print(f"Received bytes: {bytes(echo)!r}")
        print(f"Decoded: {echo.decode('utf-8')}")
    print("Socket closed.")


if __name__ == "__main__":
    main()

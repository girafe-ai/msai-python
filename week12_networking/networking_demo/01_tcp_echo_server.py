import os
import socket

from common import ECHO_PORT, HOST

BUFFER_SIZE = 1024


def main() -> None:
    print("01 - TCP echo server")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.bind((HOST, ECHO_PORT))
        listener.listen()
        print(f"Server PID: {os.getpid()}")
        print(f"Listening socket fd: {listener.fileno()}")
        print(f"Listening on {HOST}:{ECHO_PORT}")
        print("Waiting in accept()...", flush=True)
        # accept() waits for a connection.
        connection, address = listener.accept()
        with connection:
            print(f"Accepted connection from {address}")
            print(f"Connected socket fd: {connection.fileno()}")
            # recv() waits for bytes or EOF. The client half-closes after hello.
            message = bytearray()
            while chunk := connection.recv(BUFFER_SIZE):
                message.extend(chunk)
            message = message * 2
            print(f"Received bytes: {bytes(message)!r}")
            print(f"Decoded: {message.decode('utf-8')}")
            connection.sendall(message)
            print("Sent echo")
    print("Sockets closed (context managers called close()).")


if __name__ == "__main__":
    main()

import socket

from common import HOST, STREAM_PORT

MESSAGES = (b"hello", b"world", b"again")


def main() -> None:
    print("02 - TCP byte stream client")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, STREAM_PORT))
        print(f"Connected to {HOST}:{STREAM_PORT}")
        for message in MESSAGES:
            sock.sendall(message)
            print(f"Application message sent: {message!r}")
    print("Socket closed. Compare these sends with the server's chunks.")


if __name__ == "__main__":
    main()

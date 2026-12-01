import socket

from common import HOST, PROTOCOL_PORT, receive_lines


def main() -> None:
    print("03 - Newline protocol client")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PROTOCOL_PORT))
        print(f"Connected to {HOST}:{PROTOCOL_PORT}")
        print("Commands: PING, UPPER <text>, LENGTH <text>, QUIT")
        replies = receive_lines(sock)
        while True:
            try:
                command = input("> ")
            except (EOFError, KeyboardInterrupt):
                print()
                break

            sock.sendall((command + "\n").encode("utf-8"))
            reply = next(replies, None)
            if reply is None:
                print("Server closed the connection.")
                break
            print(reply)
            if command == "QUIT":
                break


if __name__ == "__main__":
    main()

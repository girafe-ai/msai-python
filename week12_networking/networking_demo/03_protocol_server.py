import socket

from common import HOST, PROTOCOL_PORT, receive_lines


def reply_to(line: str) -> str:
    # Command names give these framed messages semantics.
    if line == "PING":
        return "PONG"
    if line == "QUIT":
        return "BYE"
    command, separator, argument = line.partition(" ")
    if separator and command == "UPPER":
        return argument.upper()
    if separator and command == "LENGTH":
        return str(len(argument))
    return "ERROR unknown command"


def main() -> None:
    print("03 - Newline protocol server")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.bind((HOST, PROTOCOL_PORT))
        listener.listen()
        print(f"Listening on {HOST}:{PROTOCOL_PORT}", flush=True)
        connection, address = listener.accept()
        with connection:
            print(f"Accepted {address}")
            for line in receive_lines(connection):
                reply = reply_to(line)
                print(f"{line!r} -> {reply!r}")
                connection.sendall((reply + "\n").encode("utf-8"))
                if line == "QUIT":
                    break


if __name__ == "__main__":
    main()

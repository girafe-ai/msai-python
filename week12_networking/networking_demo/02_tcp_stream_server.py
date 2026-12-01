import socket

from common import HOST, STREAM_PORT

CHUNK_SIZE = 4


def main() -> None:
    print("02 - TCP byte stream server")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.bind((HOST, STREAM_PORT))
        listener.listen()
        print(f"Listening on {HOST}:{STREAM_PORT}", flush=True)
        connection, address = listener.accept()
        with connection:
            print(f"Accepted {address}. Reading up to {CHUNK_SIZE} bytes at a time.")
            stream = bytearray()
            number = 0
            while chunk := connection.recv(CHUNK_SIZE):
                number += 1
                print(f"Chunk {number}: {chunk!r}")
                stream.extend(chunk)
            print(f"Ordered bytes at EOF: {bytes(stream)!r}")
            print("The receiver needs its own framing rule.")


if __name__ == "__main__":
    main()

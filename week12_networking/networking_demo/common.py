import socket
from collections.abc import Iterator

HOST = "127.0.0.1"
ECHO_PORT = 9000
STREAM_PORT = 9001
PROTOCOL_PORT = 9002
HTTP_PORT = 8000
BASE_URL = f"http://{HOST}:{HTTP_PORT}"
STUDENT_PATH = "/students/42"



def receive_lines(sock: socket.socket, chunk_size: int = 8) -> Iterator[str]:
    # TCP gives us bytes. Newline gives us message boundaries.
    pending = b""
    while chunk := sock.recv(chunk_size):
        pending += chunk
        while b"\n" in pending:
            line, pending = pending.split(b"\n", 1)
            yield line.decode("utf-8")
    if pending:
        raise EOFError("Connection closed before the final newline")

import socket

from common import HOST, HTTP_PORT, STUDENT_PATH

BUFFER_SIZE = 4096
TIMEOUT = 5


def main() -> None:
    print("04 - HTTP/1.1 over a raw TCP socket")
    request_line = f"GET {STUDENT_PATH} HTTP/1.1"
    host_header = f"Host: {HOST}:{HTTP_PORT}"
    request = f"{request_line}\r\n{host_header}\r\nConnection: close\r\n\r\n"
    #print(f"Request bytes: {request.encode('ascii')!r}")
    print(f"Request:\n{request}")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(TIMEOUT)
        sock.connect((HOST, HTTP_PORT))
        sock.sendall(request.encode("ascii"))
        response = bytearray()
        while chunk := sock.recv(BUFFER_SIZE):
            response.extend(chunk)

    print("\nRaw response (read through EOF):")
    print(response.decode("utf-8").replace("\r\n", "\n"))
    method, target, version = request_line.split()
    print(f"\n{method} -> HTTP method")
    print(f"{target} -> request target")
    print(f"{version} -> HTTP version")
    print(f"{host_header} -> header")


if __name__ == "__main__":
    main()
